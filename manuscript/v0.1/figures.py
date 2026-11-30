"""Generate illustrative plots from the stated equations, not external observations."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'figure.dpi':160,'axes.labelsize':10,'legend.fontsize':9})
a,b,c,d,e,f,g=1.2,.35,1.,.3,.55,.25,.45
x=np.array([.01,.01,.01]); vals=[x.copy()]; dt=.01
for i in range(4000):
 r,z,h=x; x=x+dt*np.array([a*h*(1-r)-b*r,c*r*(1-z)-d*z,e*z+f-g*h]); vals.append(x.copy())
fig,ax=plt.subplots(figsize=(6.7,2.8)); time=np.arange(4001)*dt
for y,label,color in zip(np.array(vals).T,[r'$R$',r'$\Psi$',r'$\Gamma$'],['#226d86','#ad662d','#4a8770']): ax.plot(time,y,label=label,color=color,lw=2)
ax.set(xlabel='Model time',ylabel='Dimensionless state',xlim=(0,40));ax.grid(alpha=.18); ax.legend(loc='lower right',ncol=3);fig.tight_layout();fig.savefig(p/'trajectories.pdf');plt.close(fig)
def eq(t):
 A=c*(g*b+a*t*(e+f*t));B=g*b*d-a*t*(c*(e+f*t)-d*f*t);C=-a*f*d*t*t
 D=np.sqrt(B*B-4*A*C);r=np.where(B>=0,-2*C/(B+D),(-B+D)/(2*A));z=c*r/(c*r+d);return t/(r*z*(1-t))
tc=.2290853819477238; kc=1.3404815423632166
fig,ax=plt.subplots(figsize=(6.7,3.2));ax.plot([0,4],[0,0],color='#226d86',lw=2,label='Stable extinction');
for t,label,color,style in [(np.linspace(.015,tc,1300),'Unstable positive branch','#ad662d','--'),(np.linspace(tc,.98,1300),'Stable positive branch','#4a8770','-')]:
 k=eq(t); m=k<=4; ax.plot(k[m],t[m],label=label,color=color,ls=style,lw=2)
ax.scatter([kc],[tc],s=27,color='#24364c',zorder=5);ax.axvline(kc,color='#777777',ls=':',lw=1);ax.annotate('Fold',xy=(kc,tc),xytext=(.42,.36),arrowprops={'arrowstyle':'->','color':'#555555'},fontsize=9);ax.set(xlabel=r'Feedback ratio $k=\alpha/\beta$',ylabel=r'Equilibrium capacity $T^*$',xlim=(0,4),ylim=(-.025,1));ax.grid(alpha=.18);ax.legend(loc='upper left',frameon=False);fig.tight_layout();fig.savefig(p/'bifurcation.pdf');plt.close(fig)
