from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
root=Path(__file__).resolve().parents[1]
res=pd.read_csv(root/'evidence/controller_results.csv')
noise=pd.read_csv(root/'evidence/notebook_02_cell_29_output_00.csv')
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':9,'axes.labelsize':9,'axes.titlesize':10,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False})
blue='#355b80';grey='#9ba9b7';orange='#9b5934'
def save(fig,name):
 fig.savefig(root/'figures'/f'{name}.pdf',bbox_inches='tight',pad_inches=.04);fig.savefig(root/'figures'/f'{name}.png',dpi=240,bbox_inches='tight',pad_inches=.04);plt.close(fig)
def subset(stage,bench):return res[(res.stage==stage)&(res.benchmark==bench)].set_index('controller')
v1=subset('Bounded residual','Multi-scenario');pid,react,noisy=v1.loc[['PID','Residual_RL_reactive','Residual_PIRL_noisy'],'IAE']; shares=np.array([pid-react,react-noisy])/(pid-noisy)*100
fig,ax=plt.subplots(1,2,figsize=(6.5,2.3),gridspec_kw={'width_ratios':[1,1.15]},layout='constrained')
a,b=ax
a.barh([0],shares[0],color=blue,height=.35);a.barh([0],shares[1],left=shares[0],color=grey,height=.35);a.text(shares[0]/2,0,f'{shares[0]:.2f}%',ha='center',va='center',color='white',fontweight='bold');a.annotate(f'{shares[1]:.2f}%',(98,.16),xytext=(92,.43),ha='right',arrowprops={'arrowstyle':'-','lw':.7});a.set_xlim(0,100);a.set_ylim(-.55,.65);a.set_yticks([]);a.set_xlabel('Share of observed IAE reduction (%)');a.set_title('(a) V1: descriptive gain split',loc='left');a.text(0,-.42,'PID → reactive',color=blue,fontsize=8);a.text(100,-.42,'Reactive → noisy',color='#4b5966',ha='right',fontsize=8)
b.plot(noise.forecast_noise,noise.IAE,marker='o',lw=1.3,ms=4,color=blue);b.set_ylim(2.695,2.706);b.yaxis.set_major_locator(MultipleLocator(.005));b.set_xlabel('Evaluation noise parameter');b.set_ylabel('IAE (°C·h)');b.set_title('(b) V1: noise sensitivity',loc='left');b.grid(alpha=.2);b.text(.02,.92,'Endpoint change: +0.21%',transform=b.transAxes,fontsize=8,va='top')
save(fig,'v1_gain_noise')
fig,axs=plt.subplots(1,2,figsize=(6.5,2.65),layout='constrained',gridspec_kw={'width_ratios':[1.05,1]})
a,b=axs
ks=['Residual_TD3_future_perturb','Residual_TD3_thermal_oracle','Residual_TD3_risk_oracle']; labels=['Disturbance','Thermal','Risk']; benches=['Fixed standard','Standard','Hard']; colors=[grey,'#7394af',blue]
for i,bench in enumerate(benches):
 v=subset('Oracle representation',bench); q=v.loc['Residual_TD3_reactive','IAE'];vals=(v.loc[ks,'IAE']/q-1)*100;a.bar(np.arange(3)+(i-1)*.23,vals,.22,label=['Fixed','Standard','Hard'][i],color=colors[i])
a.axhline(0,color='#555',lw=.7);a.set_xticks(range(3),labels);a.set_ylabel('IAE change vs reactive (%)');a.set_title('(a) V2: information configurations',loc='left');a.legend(frameon=False,fontsize=7,loc='upper right');a.grid(axis='y',alpha=.15)
hard=subset('Oracle representation','Hard');react=hard.loc['Residual_TD3_reactive','IAE']; auth=pd.read_csv(root/'evidence/Authority_Diagnostic_Results.csv');auth=auth[auth.benchmark=='V2 hard']; off=[(4,5),(4,5),(4,5),(-4,-11)];
for (_,r),o,lab in zip(auth.iterrows(),off,['Reactive','Disturbance','Thermal','Risk']):
 b.scatter(r.bound_utilization_pct,r.IAE_change_vs_reactive_pct,color=blue,s=25);b.annotate(lab,(r.bound_utilization_pct,r.IAE_change_vs_reactive_pct),xytext=o,textcoords='offset points',fontsize=8,ha='right' if o[0]<0 else 'left')
b.axhline(0,color='#777',lw=.7,ls='--');b.set_xlim(54,85);b.set_ylim(-12.5,7.5);b.set_xlabel('Residual bound use (%)');b.set_ylabel('IAE change vs reactive (%)');b.set_title('(b) V2: correction magnitude',loc='left');b.grid(alpha=.15)
save(fig,'v2_information_authority')
fig,axs=plt.subplots(1,2,figsize=(6.5,2.5),layout='constrained')
short={'PID':'PID','PID_FF':'PID+FF','Residual_PIRL_noisy':'Noisy','Residual_PIRL_perfect':'Perfect','Residual_RL_reactive':'Reactive','Residual_TD3_reactive':'Reactive','Residual_TD3_future_perturb':'Disturbance','Residual_TD3_thermal_oracle':'Thermal','Residual_TD3_risk_oracle':'Risk'}
for a,df,title,offsets in [(axs[0],v1,'(a) V1 multi-scenario',{'Noisy':(-8,-15),'Perfect':(-3,12),'Reactive':(5,2),'PID':(5,-8),'PID+FF':(5,4)}),(axs[1],hard,'(b) V2 hard',{'Risk':(-4,-13),'Thermal':(-4,-12),'Reactive':(-4,8),'Disturbance':(-4,10),'PID':(5,-6),'PID+FF':(5,5)})]:
 for k,r in df.iterrows():
  lab=short[k];o=offsets[lab];a.scatter(r.IAVU,r.IAE,color=grey if k.startswith('PID') else blue,s=26,marker='s' if k.startswith('PID') else 'o');a.annotate(lab,(r.IAVU,r.IAE),xytext=o,textcoords='offset points',fontsize=8,ha='right' if o[0]<0 else 'left')
 a.set_title(title,loc='left');a.set_xlabel('IAVU (time-weighted variation)');a.set_ylabel('IAE (°C·h)');a.grid(alpha=.18);a.margins(x=.20,y=.21)
save(fig,'tracking_activity')
print('shares', shares,'noise range',noise.IAE.min(),noise.IAE.max(),'endpoint delta %',(noise.IAE.iloc[-1]/noise.IAE.iloc[0]-1)*100)
