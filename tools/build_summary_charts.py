from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets'/'summary'; OUT.mkdir(parents=True,exist_ok=True)
RESULTS=ROOT/'projects/b6-transmission-headroom/results'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#c6cdd2','axes.labelcolor':'#34424d','xtick.color':'#34424d','ytick.color':'#34424d','text.color':'#24343e','figure.facecolor':'white','axes.facecolor':'white','axes.axisbelow':True,'grid.color':'#e3e8eb','grid.linewidth':.7,'savefig.dpi':260})
BLUE='#305B7C'; TEAL='#39776E'; GREY='#9ca6ad'; RED='#AE7060'
def base(title,subtitle,source):
    fig,ax=plt.subplots(figsize=(8.0,4.25)); fig.subplots_adjust(left=.28,right=.93,top=.76,bottom=.22)
    fig.text(.045,.94,title,fontsize=14,weight='medium'); fig.text(.045,.865,subtitle,fontsize=9.5,color='#55646e'); fig.text(.045,.045,source,fontsize=7.5,color='#55646e'); ax.tick_params(length=0); return fig,ax
def save(fig,name):
    fig.savefig(OUT/(name+'.png'),facecolor='white'); plt.close(fig)
d=pd.read_csv(RESULTS/'b6_benchmark_results.csv'); labels=['Original controls','Original + B6','Nonlinear controls','Nonlinear + B6','Flexible B6']
fig,ax=base('B6 headroom improves historical event discrimination','ROC AUC | 6,334 observed evaluation periods, 132 represented days','Source: saved B6 benchmark results; exploratory, previously examined evaluation period.')
y=list(range(len(d))); ax.barh(y,d.ROC_AUC,color=[GREY,BLUE,GREY,BLUE,TEAL],height=.62); ax.set_yticks(y,labels); ax.invert_yaxis(); ax.set_xlim(0,1.04); ax.set_xticks([0,.2,.4,.6,.8,1]); ax.grid(axis='x');
for i,v in enumerate(d.ROC_AUC): ax.text(v+.015,i,f'{v:.3f}',va='center',fontsize=10)
save(fig,'b6-benchmark-auc')
u=pd.read_csv(RESULTS/'b6_benchmark_uncertainty.csv'); u=u[(u.Metric=='AUC_delta') & (u.Added_model.str.startswith('M3'))].iloc[0]
fig,ax=base('Incremental B6 signal survives a stronger baseline','Change in ROC AUC, nonlinear controls + linear B6 versus nonlinear controls','Source: saved B6 uncertainty results; 500 paired day-level bootstrap resamples.')
v=u.Point_estimate; lo=u['Bootstrap_2.5pct']; hi=u['Bootstrap_97.5pct']; ax.errorbar(v,0,xerr=[[v-lo],[hi-v]],fmt='o',color=BLUE,capsize=5,markersize=8,lw=2); ax.axvline(0,color=GREY,ls='--'); ax.set_xlim(-.015,.1); ax.set_ylim(-.7,.65); ax.set_yticks([0],['AUC difference']); ax.grid(axis='x'); ax.text(v,.25,f'+{v:.3f}  (95% interval +{lo:.3f} to +{hi:.3f})',ha='center',fontsize=10); save(fig,'b6-auc-uncertainty')
# Norway figures are transcriptions of the published Markdown summary, not event-level reconstructions.
fig,ax=base('From outage disclosures to independent return windows','Successive sample-selection stages (non-overlap reduces mechanical overlap)','Source: Norwegian gas/TTF portfolio note; published counts, not a new event reconstruction.')
labels=['Audited messages','Eligible first revisions','Unique market anchors','Selected non-overlapping anchors']; vals=[376,166,130,82]; ax.barh(range(4),vals,color=[GREY,GREY,BLUE,TEAL],height=.62); ax.invert_yaxis(); ax.set_yticks(range(4),labels,fontsize=9); ax.set_xlim(0,430); ax.grid(axis='x');
for i,v in enumerate(vals):ax.text(v+8,i,str(v),va='center')
# Fix headline: non-overlap does not establish statistical independence.
fig.texts[0].set_text('From outage disclosures to selected market windows'); save(fig,'norway-event-funnel')
fig,ax=base('Selected daily returns do not establish a directional shift','Median anchor-to-next-observation return | 82 selected anchors, %','Source: Norwegian gas/TTF portfolio note; reported bootstrap interval, independence not established.')
v=.057;lo=-.526;hi=.925;ax.errorbar(v,0,xerr=[[v-lo],[hi-v]],fmt='o',color=TEAL,capsize=5,markersize=8,lw=2);ax.axvline(0,color=GREY,ls='--');ax.set_xlim(-.85,1.25);ax.set_ylim(-.7,.65);ax.set_yticks([0],['Median return']);ax.grid(axis='x');ax.text(v,.25,'+0.057%  (95% interval −0.526% to +0.925%)',ha='center',fontsize=10);save(fig,'norway-return-interval')
