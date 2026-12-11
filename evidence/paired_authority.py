"""Offline paired intervention on PID-visited states, exact synthetic future.
No trained policy or online gating; test fixed +8 pp on first step only.
"""
from pathlib import Path
import ast,json, numpy as np,pandas as pd
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
nb=json.loads(next((ROOT/'WCASET_Conference_Notebooks').glob('04*.ipynb')).read_text())
ns={}
for i in [3,5,6,7]:
 t=ast.parse(''.join(nb['cells'][i]['source']))
 if i!=3:t=ast.Module(body=[n for n in t.body if isinstance(n,(ast.FunctionDef,ast.ClassDef))],type_ignores=[])
 exec(compile(t,'source_v2','exec'),ns)
H=6; dt=1/12; rows=[]; futures=[]; oracle=[]
for scenario in ['clear','variable_clouds','late_heat_peak','double_peak','meeting_rush','cloud_break','compound_shock']:
 for seed in [1001,1002,1003]:
  p=ns['generate_profiles'](scenario=scenario,seed=seed,hard=True)
  env=ns['V2ResidualEnv'](profiles=p,mode='reactive',seed=seed,guard_against_pid=False);env.reset(profiles=p)
  while not env.done:
   k=env.k
   if k+H<=env.n_steps and 23<=env.Tin<=26:
    rows.append(dict(scenario=scenario,seed=seed,k=k,T=env.Tin,cmd=env.fan_cmd,eff=env.fan_eff,I=env.pid.integral,prev=env.pid.prev_error))
    futures.append(np.stack([p[key][k:k+H] for key in ['T_out','Np','Q_solar','T_ref']],axis=1));oracle.append(env._oracle_rollout_pid_future()['Tin_path'])
   vals=env._current_values();target=env.pid.compute(env.Tin,vals['T_ref'],dt,update=True);ns['apply_target_to_env'](env,target,vals)
df=pd.DataFrame(rows);f=np.asarray(futures);N=len(df)
def simulate(r,noise,forecast=None):
 if forecast is None: forecast=f
 # all states, independent process-noise replicas; same draws across interventions
 T,cmd,eff,I,prev=[df[c].to_numpy()[:,None].copy() for c in ['T','cmd','eff','I','prev']]
 Ts=[]; E=[]; C=[]; delta0=None
 for h in range(H):
  tout,n,q,ref=(forecast[:,h,i,None] for i in range(4));e=T-ref;I=I+e*dt
  pid=np.clip(30*e+1.2*I+.8*(e-prev)/dt,0,100);prev=e
  target=np.clip(pid+(r if h==0 else 0),0,100)
  cmd=np.clip(cmd+np.clip(target-cmd,-10,10),0,100)
  eff=eff+.22*(cmd-eff)
  if h==0:delta0=cmd.copy()
  T=T+.012*(tout-T)+.020*n+.00036*q-.020*eff+noise[:,:,h]
  Ts.append(T);E.append(np.broadcast_to((eff/100)**2,T.shape));C.append(np.abs(T-ref))
 Ts=np.stack(Ts,axis=-1)
 return Ts, np.sum(C,axis=0)*dt,np.sum(E,axis=0)*dt,np.sum((Ts<23)|(Ts>26),axis=-1)*5,delta0
z=np.zeros((N,1,H));base=simulate(0,z);assert np.max(np.abs(base[0][:,0,:]-np.asarray(oracle)))<3e-6
# Exact disturbance trajectories; independent future process draws paired between alternatives.
noise=np.random.default_rng(20261211).normal(0,.03,(N,16,H))
a=simulate(0,noise);b=simulate(8,noise)
df['forecast_max']=base[0][:,0,:].max(axis=1)
df['predicted_crossing']=df.forecast_max>26
persistence=f.copy();persistence[:,:,:3]=f[:,0:1,:3]
df['persistence_crossing']=simulate(0,z,persistence)[0][:,0,:].max(axis=1)>26
df['delta_cmd_first']=(b[4]-a[4])[:,0]
df['benefit_iae']=(a[1]-b[1]).mean(axis=1)
df['extra_effort']=(b[2]-a[2]).mean(axis=1)
df['benefit_band_min']=(a[3]-b[3]).mean(axis=1)
df['base_iae']=a[1].mean(axis=1);df['candidate_iae']=b[1].mean(axis=1)
df['effective']=df.delta_cmd_first>1e-8
assert (df.delta_cmd_first>=-1e-8).all() and (df.delta_cmd_first<=8+1e-8).all()
assert np.isfinite(df.select_dtypes('number')).all().all()
assert (~df.effective).sum()==0 or np.max(np.abs(df.loc[~df.effective,'benefit_iae']))<1e-8
# Report all in-band states, then feasibility stratification; no significance tests on overlapping states.
summary=[]
for label,mask in [('No predicted crossing',~df.predicted_crossing),('Predicted crossing',df.predicted_crossing)]:
 for subset in ['All','Effective only']:
  g=df[mask & (df.effective if subset=='Effective only' else True)]
  summary.append(dict(group=label,subset=subset,n=len(g),effective_pct=100*g.effective.mean(),positive_iae_pct=100*(g.benefit_iae>1e-8).mean(),mean_iae_pid=g.base_iae.mean(),mean_iae_pulse=g.candidate_iae.mean(),mean_iae_benefit=g.benefit_iae.mean(),mean_extra_effort=g.extra_effort.mean(),mean_band_minutes_saved=g.benefit_band_min.mean(),mean_initial_T=g['T'].mean()))
s=pd.DataFrame(summary);df.to_csv(ROOT/'evidence/paired_authority_states.csv',index=False);s.to_csv(ROOT/'evidence/paired_authority_summary.csv',index=False)
strata=df.groupby(['predicted_crossing','persistence_crossing']).agg(n=('T','size'),benefit=('benefit_iae','mean'),saved=('benefit_band_min','mean'),energy=('extra_effort','mean')).reset_index();strata.to_csv(ROOT/'evidence/paired_authority_persistence.csv',index=False);print(strata);print('oracle agreement',np.max(np.abs(base[0][:,0,:]-np.asarray(oracle))));print(s.to_string(index=False));print('total',N)
fig,ax=plt.subplots(figsize=(5.6,2.0)); vals=strata.saved.to_numpy(); bars=ax.barh(['Neither forecast','Exact future only','Both forecasts'],vals,color=['#858585','#286b91','#286b91']);ax.bar_label(bars,fmt='%.3f',padding=3,fontsize=9);ax.set_xlim(0,2.9);ax.set_xlabel('Mean minutes outside band avoided (30-min horizon)');ax.grid(axis='x',alpha=.2);ax.invert_yaxis();fig.tight_layout();fig.savefig(ROOT/'figures/paired_authority.pdf');fig.savefig(ROOT/'figures/paired_authority.png',dpi=200);plt.close(fig)
