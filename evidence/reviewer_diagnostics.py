"""Regenerate NB03 evaluation inputs, episode-level sensitivity and reviewer plots."""
from pathlib import Path
import ast,json,itertools
import numpy as np,pandas as pd
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
nb=json.loads(next((ROOT/'WCASET_Conference_Notebooks').glob('03_PAPER*.ipynb')).read_text());ns={'np':np}
t=ast.parse(''.join(nb['cells'][5]['source']));t=ast.Module(body=[n for n in t.body if isinstance(n,(ast.FunctionDef,ast.ClassDef))],type_ignores=[]);exec(compile(t,'nb03_generator','exec'),ns)
scenarios=['clear','variable_clouds','late_heat_peak','double_peak','meeting_rush','cloud_break','compound_shock']
keys=[('fixed','compound_shock',999)]+[('multi',s,k) for s,k in itertools.product(scenarios,[1001,1002,1003])]
frames=[]; out=ROOT/'data'/'nb03_profiles';out.mkdir(exist_ok=True)
for kind,scenario,seed in keys:
 p=ns['generate_profiles'](scenario,seed=seed);q=ns['generate_profiles'](scenario,seed=seed)
 cols=['time_h','T_out','Np','Q_solar','T_ref'];assert all(np.array_equal(p[k],q[k]) for k in cols)
 z=pd.DataFrame({k:p[k] for k in cols});assert len(z)==144 and np.isfinite(z.to_numpy()).all();z.insert(0,'step',range(144));z.insert(0,'seed',seed);z.insert(0,'scenario',scenario);z.insert(0,'benchmark',kind)
 frames.append(z)
for (kind,seed),g in pd.concat(frames).groupby(['benchmark','seed']):g.to_csv(out/f'{kind}_{seed}.csv',index=False)
print('NB03 evaluation profiles',len(frames),'rows',sum(map(len,frames)))
d=pd.concat([pd.read_csv(f) for f in sorted((ROOT/'evidence/paired_states').glob('*.csv'))]);g=d[d.predicted_crossing & ~d.persistence_crossing];group=g.groupby(['scenario','seed']);ep=group.agg(n=('k','size'),band_min_saved=('benefit_band_min','mean'),mean_applied_pp=('delta_cmd_first','mean')).reset_index();ep['leave_one_episode_out_mean']=[g.loc[~((g.scenario==x.scenario)&(g.seed==x.seed)),'benefit_band_min'].mean() for x in ep.itertuples()];ep.to_csv(ROOT/'evidence/paired_crossing_episode_sensitivity.csv',index=False);assert len(g)==13 and len(ep)==4
print(ep.to_string(index=False))
# Plot strongest reference results without changing historical plots.
pid=pd.read_csv(ROOT/'evidence/pid_tuning_summary.csv');mpc=pd.read_csv(ROOT/'evidence/mpc_summary.csv');hist=pd.read_csv(ROOT/'evidence/controller_results.csv');h=hist[hist.source.eq('04:22:0')].set_index('controller')
rows=[('Original PID',float(pid.loc[pid.method=='Original PID','IAE'].iloc[0])),('IAE-tuned PID',float(pid.loc[pid.method=='IAE-tuned PID','IAE'].iloc[0])),('Reactive residual',h.loc['Residual_TD3_reactive','IAE']),('Risk oracle',h.loc['Residual_TD3_risk_oracle','IAE'])]+[(x.method,x.IAE) for x in mpc.itertuples()];rows.sort(key=lambda x:x[1]);fig,ax=plt.subplots(figsize=(6,2.8));bars=ax.barh([x[0] for x in rows],[x[1] for x in rows],color=['#286b91' if x[0] in ['Reactive residual','Risk oracle'] else '#858585' for x in rows]);ax.bar_label(bars,fmt='%.3f',padding=3);ax.invert_yaxis();ax.set_xlim(0,5.8);ax.set_xlabel('Mean IAE (°C·h), V2 hard');ax.grid(axis='x',alpha=.2);fig.tight_layout();fig.savefig(ROOT/'figures/strong_reference_comparison.png',dpi=180);plt.close(fig)
