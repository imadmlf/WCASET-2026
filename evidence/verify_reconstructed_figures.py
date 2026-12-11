from pathlib import Path
import io,json,zipfile
import numpy as np,pandas as pd
root=Path(__file__).resolve().parent
res=pd.read_csv(root/'controller_results.csv'); check=[]; noise_check=[]
archive=root/'source_notebooks.zip'
if not archive.exists():
 with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED) as z:
  for file in sorted((root.parent/'WCASET_Conference_Notebooks').glob('*.ipynb')):
   if file.name[:2] in {'01','02','04'}: z.write(file,file.name)
with zipfile.ZipFile(archive) as z:
 for f in z.namelist():
  n=int(f[:2]); nb=json.loads(z.read(f))
  for k in {1:[27,29],2:[24,26,29],4:[14,15,22]}[n]:
   df=pd.read_html(io.StringIO(''.join(nb['cells'][k]['outputs'][0]['data']['text/html'])))[0]
   if isinstance(df.columns,pd.MultiIndex):df.columns=[b if i==0 else a for i,(a,b) in enumerate(df.columns)]
   key='forecast_noise' if (n,k)==(2,29) else 'controller';df.rename(columns={df.columns[0]:key},inplace=True)
   src=f'{n:02d}:{k}:0'
   data=pd.read_csv(root/'notebook_02_cell_29_output_00.csv') if key=='forecast_noise' else res[res.source==src]
   for _,r in df.iterrows():
    match=data[np.isclose(data[key],r[key])] if key=='forecast_noise' else data[data[key]==r[key]]
    assert len(match)==1,(src,r[key]); m=match.iloc[0]
    for c in df.columns[1:]:
     if c in m and pd.notna(r[c]):
      a,b=float(r[c]),float(m[c]); row=[src,r[key],c,a,b,np.isclose(a,b,atol=1e-8,rtol=0)]
      (noise_check if key=='forecast_noise' else check).append(row)
cols=['source','controller_or_noise','metric','notebook','archive','match']
for rows,name in [(check,'reconstruction_saved_values_check.csv'),(noise_check,'reconstruction_noise_check.csv')]:
 df=pd.DataFrame(rows,columns=cols);df.to_csv(root/name,index=False);assert df.match.all();print(name,len(df),'all match')
a=pd.read_csv(root/'Authority_Diagnostic_Results.csv');assert np.allclose(a.bound_utilization_pct,100*a.mean_abs_requested_residual/8,atol=1e-8,rtol=0)
print('authority bound checks',len(a))
# Cross-check authority source values and relative changes against the verified archive.
name_map = {
 'V1 multi-scenario': ('02:26:0', {'Reactive residual':'Residual_RL_reactive','Perfect forecast':'Residual_PIRL_perfect','Noisy forecast':'Residual_PIRL_noisy'}),
 'V2 hard': ('04:22:0', {'Reactive residual':'Residual_TD3_reactive','Future disturbance':'Residual_TD3_future_perturb','Thermal oracle':'Residual_TD3_thermal_oracle','Risk oracle':'Residual_TD3_risk_oracle'})}
for bench,(src,names) in name_map.items():
 d=res[res.source==src].set_index('controller'); base=d.loc[names['Reactive residual'],'IAE']
 for row in a[a.benchmark==bench].itertuples():
  orig=d.loc[names[row.method]]
  assert np.isclose(row.IAE_C_h,orig.IAE,rtol=0,atol=1e-8)
  assert np.isclose(row.mean_abs_requested_residual,orig.Mean_abs_residual,rtol=0,atol=1e-8)
  assert np.isclose(row.IAE_change_vs_reactive_pct,100*(orig.IAE/base-1),rtol=0,atol=1e-7)
print('7 diagnostic rows verified against archived source metrics')
