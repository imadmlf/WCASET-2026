from pathlib import Path
import ast,json,itertools
import numpy as np,pandas as pd
ROOT=Path(__file__).resolve().parents[1]
nb=json.loads(next((ROOT/'WCASET_Conference_Notebooks').glob('04_PAPER*.ipynb')).read_text())
ns={}
for i in [3,5,6,7]:
 t=ast.parse(''.join(nb['cells'][i]['source']))
 if i!=3:t=ast.Module(body=[n for n in t.body if isinstance(n,(ast.FunctionDef,ast.ClassDef))],type_ignores=[])
 exec(compile(t,'source_v2','exec'),ns)
scenarios=['clear','variable_clouds','late_heat_peak','double_peak','meeting_rush','cloud_break','compound_shock']
# Calibration seeds separate from the archived evaluation seeds; select solely by mean IAE.
# Same plant, start state, slew, lag, process draws and metric convention as historical PID.
def evaluate(gains,seeds):
 G=np.asarray(gains,float); profiles=[]; init=[]; noises=[]; keys=[]
 for scenario,seed in itertools.product(scenarios,seeds):
  p=ns['generate_profiles'](scenario,seed=seed,hard=True)
  env=ns['V2ResidualEnv'](profiles=p,mode='reactive',seed=seed,guard_against_pid=False);env.reset(profiles=p)
  init.append(env.Tin);noises.append(env.rng.normal(0,.03,144));profiles.append(np.stack([p[k] for k in ['T_out','Np','Q_solar']],axis=0));keys.append((scenario,seed))
 p=np.asarray(profiles);z=np.asarray(noises);shape=(len(G),len(keys));T=np.broadcast_to(init,shape).copy();cmd=np.full(shape,15.);eff=np.full(shape,10.);I=np.zeros(shape);prev=np.zeros(shape);iae=np.zeros(shape);energy=np.zeros(shape);iav=np.zeros(shape);out=np.zeros(shape);dt=1/12
 kp,ki,kd,aw=G.T[:,:,None] if False else [G[:,i,None] for i in range(4)]
 for k in range(144):
  e=T-25;candidate=I+e*dt;deriv=(e-prev)/dt;raw=kp*e+ki*candidate+kd*deriv
  # Conditional integration prevents further windup at amplitude saturation.
  freeze=(aw>0)&(((raw>100)&(e>0))|((raw<0)&(e<0)))
  I=np.where(freeze,I,candidate);target=np.clip(kp*e+ki*I+kd*deriv,0,100);prev=e;old=cmd.copy();cmd=np.clip(cmd+np.clip(target-cmd,-10,10),0,100);eff+=.22*(cmd-eff)
  T=T+.012*(p[:,0,k]-T)+.020*p[:,1,k]+.00036*p[:,2,k]-.020*eff+z[:,k]
  iae+=np.abs(T-25)*dt;energy+=(eff/100)**2*dt;out+=5*((T<23)|(T>26));iav+=max(0,min(k+1,143)-1)*dt*np.abs(cmd-old)
 return np.stack([iae,energy,iav,out],axis=-1),keys
base=(30,1.2,.8,0)
grid=[base]+list(itertools.product([15,30,45,60,90,120],[0,1.2,3,6,12],[0,.4,.8,1.6],[1]))
cal,_=evaluate(grid,[2001,2002,2003]); idx=int(cal[:,:,0].mean(axis=1).argmin());best=grid[idx];print('selected',best,'grid',len(grid))
caldf=pd.DataFrame(grid,columns=['Kp','Ki','Kd','antiwindup']);caldf['calibration_IAE']=cal[:,:,0].mean(axis=1);caldf['selected']=np.arange(len(grid))==idx
caldf.to_csv(ROOT/'evidence/pid_tuning_grid.csv',index=False)
res,keys=evaluate([base,best],[1001,1002,1003]);rows=[]
for method,g,vals in zip(['Original PID','IAE-tuned PID'],[base,best],res):
 for (scenario,seed),v in zip(keys,vals):rows.append(dict(method=method,scenario=scenario,seed=seed,Kp=g[0],Ki=g[1],Kd=g[2],antiwindup=g[3],IAE=v[0],Energy_proxy=v[1],IAVU=v[2],Outside_min=v[3]))
df=pd.DataFrame(rows);df.to_csv(ROOT/'evidence/pid_tuning_evaluation.csv',index=False);summary=df.groupby('method')[['IAE','Energy_proxy','IAVU','Outside_min']].mean();summary.to_csv(ROOT/'evidence/pid_tuning_summary.csv');print(summary.to_string());assert abs(summary.loc['Original PID','IAE']-5.203997)<1e-5
