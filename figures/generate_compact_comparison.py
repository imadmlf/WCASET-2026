from pathlib import Path
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size':9,'font.family':'DejaVu Sans','pdf.fonttype':42})
fig=plt.figure(figsize=(6.7,2.35),layout='constrained'); gs=fig.add_gridspec(2,2,height_ratios=[4.7,1],width_ratios=[1,1.1]); a=fig.add_subplot(gs[0,0]); b=fig.add_subplot(gs[0,1]); c=fig.add_subplot(gs[1,:]);
vals=[4.552636,4.863733,2.535354,2.454135,2.449908];a.barh(['PID','PID + FF','Reactive','Perfect','Noisy'],vals,color=['#697681','#9ba6ae','#203a56','#167d82','#167d82']);a.invert_yaxis();a.set_xlim(0,5.65);a.set_xlabel('IAE (°C h)');a.set_title('V1: residual control',fontsize=10);a.bar_label(a.containers[0],fmt='%.2f',padding=2,fontsize=8)
vals=[4.15,-7.56,-9.66];b.barh(['Future disturbance','Thermal oracle','Risk oracle'],vals,color=['#a76429','#167d82','#167d82']);b.invert_yaxis();b.axvline(0,color='#333333',lw=.7);b.set_xlim(-13.5,7);b.set_xlabel('IAE change vs reactive (%)');b.set_title('V2: hard benchmark',fontsize=10);b.bar_label(b.containers[0],fmt='%.2f',padding=2,fontsize=8)
for ax in (a,b): ax.spines[['top','right','left']].set_visible(False);ax.tick_params(length=0);ax.grid(axis='x',alpha=.15);ax.set_axisbelow(True)
c.set_xlim(0,100);c.set_ylim(0,1);c.barh(.22,95.94,height=.34,color='#203a56');c.barh(.22,4.06,left=95.94,height=.34,color='#167d82');c.text(0,.8,'V1 observed IAE reduction: PID → reactive 95.94%; reactive → noisy 4.06%',fontsize=8,va='center');c.axis('off');fig.savefig(Path(__file__).with_name('compact_comparison.pdf'),bbox_inches='tight',pad_inches=.03)
