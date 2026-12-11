from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import MultipleLocator
root=Path(__file__).resolve().parents[1];res=pd.read_csv(root/'evidence/controller_results.csv'); auth=pd.read_csv(root/'evidence/Authority_Diagnostic_Results.csv');noise=pd.read_csv(root/'evidence/notebook_02_cell_29_output_00.csv')
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.labelsize':9,'xtick.labelsize':8.5,'ytick.labelsize':8.5,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42,'axes.axisbelow':True})
blue='#286b91'; grey='#858585'; dark='#304a5d'
labels={'PID':'PID','PID_FF':'PID + FF','PIRL_perfect_TD3':'Direct perfect','PIRL_noisy_TD3':'Direct noisy','RL_reactive_TD3':'Direct reactive','Residual_RL_reactive':'Reactive residual','Residual_PIRL_perfect':'Perfect residual','Residual_PIRL_noisy':'Noisy residual','Residual_TD3_reactive':'Reactive residual','Residual_TD3_future_perturb':'Future disturbance','Residual_TD3_thermal_oracle':'Thermal oracle','Residual_TD3_risk_oracle':'Risk oracle'}
def get(stage,b):return res[(res.stage==stage)&(res.benchmark==b)]
def save(fig,name):
 fig.savefig(root/'figures'/f'{name}.pdf',bbox_inches='tight',pad_inches=.04);fig.savefig(root/'figures'/f'{name}.png',bbox_inches='tight',dpi=300,pad_inches=.04);plt.close(fig)
def bars(df,name):
 df=df.sort_values('IAE');fig,ax=plt.subplots(figsize=(3.45,1.48 if len(df)<5 else 1.65),layout='constrained'); y=np.arange(len(df)); vals=df.IAE.to_numpy();
 ax.barh(y,vals,height=.68,color=[grey if c.startswith('PID') else blue for c in df.controller]);ax.set_yticks(y,[labels[c] for c in df.controller]);ax.invert_yaxis();ax.set_xlim(0,max(vals)*1.20);ax.set_xlabel('Mean IAE (°C·h)');ax.grid(axis='x',alpha=.23); ax.axvline(float(df.loc[df.controller=='PID','IAE'].iloc[0]),color=grey,ls='--',lw=.8,zorder=0)
 for i,v in enumerate(vals):ax.text(v+max(vals)*.025,i,f'{v:.3f}',va='center',fontsize=8,color=dark)
 save(fig,name)
bars(get('Initial direct TD3','Multi-scenario'),'baseline_iae');bars(get('Bounded residual','Multi-scenario'),'v1_iae');hard=get('Oracle representation','Hard');bars(hard,'v2_hard_iae')
fig,ax=plt.subplots(figsize=(3.45,1.48),layout='constrained');ax.plot(noise.forecast_noise,noise.IAE,'o-',color=blue,ms=4,lw=1.3);ax.set_xlabel('Evaluation noise parameter');ax.set_ylabel('IAE (°C·h)');ax.set_ylim(2.695,2.706);ax.yaxis.set_major_locator(MultipleLocator(.005));ax.grid(alpha=.2);save(fig,'noise_sensitivity')
fig,ax=plt.subplots(figsize=(3.45,1.70),layout='constrained');offsets={'PID':(4,5),'PID_FF':(4,4),'Residual_TD3_reactive':(4,11),'Residual_TD3_future_perturb':(-4,10),'Residual_TD3_thermal_oracle':(-4,-10),'Residual_TD3_risk_oracle':(3,-9)};short={'PID':'PID','PID_FF':'PID+FF','Residual_TD3_reactive':'Reactive','Residual_TD3_future_perturb':'Disturbance','Residual_TD3_thermal_oracle':'Thermal','Residual_TD3_risk_oracle':'Risk'}
for _,r in hard.iterrows():
 k=r.controller;off=offsets[k];ax.scatter(r.IAVU,r.IAE,c=grey if k.startswith('PID') else blue,marker='s' if k.startswith('PID') else 'o',s=26);ax.annotate(short[k],(r.IAVU,r.IAE),xytext=off,textcoords='offset points',ha='right' if off[0]<0 else 'left',fontsize=8)
ax.set_xlim(1075,1300);ax.set_ylim(2.1,6.05);ax.set_xlabel('IAVU (time-weighted variation)');ax.set_ylabel('IAE (°C·h)');ax.grid(alpha=.2);save(fig,'tracking_hard')
au=auth[auth.benchmark=='V2 hard'].sort_values('bound_utilization_pct')
fig,ax=plt.subplots(figsize=(3.45,1.48),layout='constrained')
y=np.arange(len(au)); vals=au.bound_utilization_pct.to_numpy()
ax.barh(y,vals,height=.68,color=[grey if m=='Reactive residual' else blue for m in au.method])
ax.set_yticks(y,[{'Reactive residual':'Reactive residual','Future disturbance':'Future disturbance','Thermal oracle':'Thermal oracle','Risk oracle':'Risk oracle'}[m] for m in au.method]);ax.invert_yaxis();ax.set_xlim(0,100);ax.set_xlabel('Mean residual bound use (%)');ax.grid(axis='x',alpha=.23);ax.axvline(float(au.loc[au.method=='Reactive residual','bound_utilization_pct'].iloc[0]),color=grey,ls='--',lw=.8,zorder=0)
for i,v in enumerate(vals):ax.text(v+2,i,f'{v:.2f}%',va='center',fontsize=8,color=dark)
save(fig,'authority_magnitude')
