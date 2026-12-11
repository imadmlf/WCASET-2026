"""Six-step actuator-constrained LP-MPC, exact future vs persistence.
Both use the same model, objective, initial conditions and process noise.
"""
from pathlib import Path
import ast,json,itertools
import numpy as np,pandas as pd
from scipy.optimize import linprog
ROOT=Path(__file__).resolve().parents[1]
nb=json.loads(next((ROOT/'WCASET_Conference_Notebooks').glob('04_PAPER*.ipynb')).read_text());ns={}
for i in [3,5,6]:
 t=ast.parse(''.join(nb['cells'][i]['source']))
 if i!=3:t=ast.Module(body=[n for n in t.body if isinstance(n,(ast.FunctionDef,ast.ClassDef))],type_ignores=[])
 exec(compile(t,'source_v2','exec'),ns)
H=6;dt=1/12;a=.988;b=.78;d=.020;g=.22
G=np.zeros((H,H));U=np.zeros((H,H));D=np.eye(H)-np.eye(H,k=-1)
for j in range(H):
 for i in range(j+1):
  U[j,i]=g*b**(j-i)
  G[j,i]=-d*sum(a**(j-l)*U[l,i] for l in range(i,j+1))
I=np.eye(H);Z=np.zeros((H,H))
A=np.vstack([np.hstack([G,-I,Z]),np.hstack([-G,-I,Z]),np.hstack([D,Z,-I]),np.hstack([-D,Z,-I]),np.hstack([D,Z,Z]),np.hstack([-D,Z,Z])]);objective=np.r_[np.zeros(H),np.ones(H),np.full(H,.003)]
def decision(T,eff,cmd,forecast):
 free=[];temp=T;ef=eff
 for tout,n,q in forecast:
  ef*=b;temp=a*temp+.012*tout+.020*n+.00036*q-d*ef;free.append(temp-25)
 free=np.array(free);pre=np.r_[cmd,np.zeros(H-1)]
 sol=linprog(objective,A_ub=A,b_ub=np.r_[-free,free,pre,-pre,10+pre,10-pre],bounds=[(0,100)]*H+[(0,None)]*(2*H),method='highs')
 if not sol.success:raise RuntimeError(sol.message)
 u=float(sol.x[0]);assert -1e-7<=u<=100+1e-7 and abs(u-cmd)<=10+1e-7
 return u
scenarios=['clear','variable_clouds','late_heat_peak','double_peak','meeting_rush','cloud_break','compound_shock'];rows=[];contrast=[]
for scenario,seed in itertools.product(scenarios,[1001,1002,1003]):
 p=ns['generate_profiles'](scenario,seed=seed,hard=True);env=ns['V2ResidualEnv'](profiles=p,mode='reactive',seed=seed,guard_against_pid=False);env.reset(profiles=p)
 init=env.Tin;noise=env.rng.normal(0,.03,144);w=np.stack([p[k] for k in ['T_out','Np','Q_solar']],axis=-1)
 for mode in ['Persistence MPC','Exact-future MPC']:
  T=init;eff=10.;cmd=15.;iae=energy=iavu=out=0.
  for k in range(144):
   f=w[np.minimum(np.arange(k,k+H),143)];pers=np.broadcast_to(w[k],(H,3));old=cmd;cmd=decision(T,eff,old,f if mode=='Exact-future MPC' else pers)
   if mode=='Persistence MPC':
    alt=decision(T,eff,old,f);contrast.append(dict(scenario=scenario,seed=seed,k=k,T=T,cmd_before=old,cmd_persistence=cmd,cmd_exact=alt,authority=abs(alt-cmd)/8))
   eff+=g*(cmd-eff);T=a*T+.012*w[k,0]+.020*w[k,1]+.00036*w[k,2]-d*eff+noise[k]
   iae+=abs(T-25)*dt;energy+=(eff/100)**2*dt;out+=5*(T<23 or T>26);iavu+=max(0,min(k+1,143)-1)*dt*abs(cmd-old)
  rows.append(dict(method=mode,scenario=scenario,seed=seed,IAE=iae,Energy_proxy=energy,IAVU=iavu,Outside_min=out))
 print(scenario,seed,flush=True)
res=pd.DataFrame(rows);res.to_csv(ROOT/'evidence/mpc_evaluation.csv',index=False);summary=res.groupby('method')[['IAE','Energy_proxy','IAVU','Outside_min']].mean();summary.to_csv(ROOT/'evidence/mpc_summary.csv');print(summary.to_string())
co=pd.DataFrame(contrast);co.to_csv(ROOT/'evidence/mpc_authority_states.csv',index=False);assert len(co)==3024
co['authority_nonzero']=co.authority>1e-6;out=co.groupby(['scenario','seed']).agg(mean_authority=('authority','mean'),fraction_nonzero=('authority_nonzero','mean'),max_authority=('authority','max')).reset_index();out.to_csv(ROOT/'evidence/mpc_authority_episode.csv',index=False);print('MPC same-state authority',co.authority.mean(),co.authority_nonzero.mean(),co.authority.max())
