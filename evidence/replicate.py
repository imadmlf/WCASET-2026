import ast,json,pathlib,os,pandas as pd,numpy as np,torch,io
ROOT=pathlib.Path(__file__).parent; NB=pathlib.Path(os.environ.get('WCASET_NOTEBOOKS', str(ROOT.parent/'WCASET_Conference_Notebooks'))); torch.set_num_threads(1)
configs={'01':([3,5,7,10,12,14,16,18,23],['clear','variable_clouds','heat_wave','occupancy_spike','late_heat_peak'],'late_heat_peak',[27,29]),'02':([3,5,7,9,11,13,15,20],['clear','variable_clouds','heat_wave','occupancy_spike','late_heat_peak','double_peak'],'late_heat_peak',[24,26]),'04':([3,5,6,7,8,10,11,14],['clear','variable_clouds','late_heat_peak','double_peak','meeting_rush','cloud_break','compound_shock'],'compound_shock',[14,15,22])}
expected=pd.read_csv(ROOT/'controller_results.csv'); rows=[]; smoke=[]; checks=[]
for num,(indices,scenarios,fixed,cells) in configs.items():
 p=next(NB.glob(num+'*.ipynb')); nb=json.loads(p.read_bytes()); ns={}
 for i in indices:
  tree=ast.parse(''.join(nb['cells'][i]['source']))
  if i!=3: tree=ast.Module(body=[n for n in tree.body if isinstance(n,(ast.FunctionDef,ast.ClassDef))],type_ignores=[])
  exec(compile(tree,str(p),'exec'),ns)
 for cell in cells:
  df=pd.read_html(io.StringIO(''.join(nb['cells'][cell]['outputs'][0]['data']['text/html'])),index_col=0)[0]
  if isinstance(df.columns,pd.MultiIndex): df.columns=df.columns.get_level_values(0)
  sub=expected[expected.source==f'{num}:{cell}:0']
  for _,r in sub.iterrows():
   for metric in df.columns:
    if metric in r.index and pd.notna(r[metric]):
     a=float(df.loc[r.controller,metric]);b=float(r[metric]);checks.append({'source':r.source,'controller':r.controller,'metric':metric,'notebook':a,'archive':b,'match':bool(np.isclose(a,b,atol=1e-6,rtol=1e-8))})
  pairs=[(fixed,999)] if cell==cells[0] else [(s,seed) for s in scenarios for seed in [1001,1002,1003]]; hard=num=='04' and cell==22
  for ctrl in ['PID']+(['PID_FF'] if num!='01' else []):
   vals=[]
   for scen,seed in pairs:
    prof=ns['generate_profiles'](scen,seed=seed,**({'hard':hard} if num=='04' else {}));hist=ns['rollout_pid' if ctrl=='PID' else 'rollout_pid_ff'](prof,seed=seed);vals.append(ns['compute_metrics'](hist));assert len(hist)==144
    if num=='04': assert hist['hard'].eq(hard).all()
   mean=pd.DataFrame(vals).mean();r=sub[sub.controller==ctrl].iloc[0]
   for m in mean.index.intersection(r.index):
    if pd.notna(mean[m]) and pd.notna(r[m]): rows.append({'source':r.source,'controller':ctrl,'episodes':len(pairs),'metric':m,'recomputed':mean[m],'recorded':r[m],'abs_error':abs(mean[m]-r[m]),'match':bool(np.isclose(mean[m],r[m],atol=1e-5,rtol=1e-8))})
  print(num,cell,'PID evaluation done',flush=True)
 pd.DataFrame(rows).to_csv(ROOT/'pid_replication.csv',index=False);pd.DataFrame(checks).to_csv(ROOT/'saved_value_check.csv',index=False)
 variants=['reactive','forecast_perfect','forecast_noisy'] if num!='04' else ['reactive','future_perturb','thermal_oracle','risk_oracle']
 for mode,hard_test in [(m,h) for h in ([False,True] if num=='04' else [False]) for m in variants]:
  fun=ns[{'01':'train_td3_agent','02':'train_residual_td3','04':'train_td3'}[num]];kwargs={'mode':mode,'episodes':3,'seed':101,'forecast_noise':0.12 if mode in ['forecast_noisy','future_perturb'] else 0.,'verbose_every':0}
  if num=='01':kwargs.update(warm_episodes=2)
  if num=='04':kwargs.update(hard=hard_test)
  agent,logs=fun(**kwargs);assert np.isfinite(logs['rewards']).all() and np.isfinite(logs['actor_losses']).all() and len(logs['actor_losses'])>0
  smoke.append({'notebook':num,'mode':mode,'hard':hard_test,'episodes':3,'actor_updates':len(logs['actor_losses']),'critic_updates':len(logs['critic_losses']),'finite':True});print('smoke',num,mode,flush=True);pd.DataFrame(smoke).to_csv(ROOT/'td3_smoke.csv',index=False)
print('PID',len(rows),sum(x['match'] for x in rows),'saved',len(checks),sum(x['match'] for x in checks),'smoke',len(smoke))
