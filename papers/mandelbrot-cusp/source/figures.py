"""Regenerate the five figures for Version 9.1,
retaining the layout of Version 7."""
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.ticker import FuncFormatter
from calculations import ROOT,orbit
dest=ROOT/'figures'
dest.mkdir(exist_ok=True)
blue='#1055AC'
crimson='#B2103B'
axis='#4b515c'
mpl.rcParams.update({'font.family':'DejaVu Sans','mathtext.fontset':'dejavusans',
 'font.size':9,'axes.edgecolor':axis,'axes.linewidth':.55,
 'xtick.color':axis,'ytick.color':axis,'xtick.labelsize':8.2,'ytick.labelsize':8.2,
 'xtick.major.size':2,'ytick.major.size':2,'xtick.major.pad':2.6,'ytick.major.pad':2.6,
 'pdf.fonttype':42,'axes.axisbelow':True,'lines.solid_capstyle':'round'})
def save(fig, name):
    fig.savefig(dest/(name+'.pdf'),dpi=450,metadata={'CreationDate':None})
    plt.close(fig)
# Figure 1. Classify a conjugate pair of parameters together.
def mandelbrot():
    u=np.linspace(-2.16,1.25,2049)
    v=np.linspace(0,1.1,661)
    c=u[None,:]+1j*v[:,None]
    q=abs(c-.25)**2
    # Shortcuts for the main cardioid and period-two disc.
    remain=(q*(q+c.real-.25)>.25*c.imag**2)&(abs(c+1)>.25)
    inside=~remain
    idx=np.flatnonzero(remain)
    c=c.ravel()[idx]; z=np.zeros_like(c)
    for k in range(500):
        z=z*z+c
        active=abs(z)<=2
        idx=idx[active];z=z[active];c=c[active]
    inside.flat[idx]=True
    fig=plt.figure(figsize=(3.13,3.13))
    ax=fig.add_axes([.008,.008,.984,.984])
    ax.imshow(np.vstack((inside[:0:-1],inside)),extent=(u[0],u[-1],-v[-1],v[-1]),
              cmap=ListedColormap(['white',blue]),interpolation='bilinear',origin='lower')
    ax.set(xlim=(-2.2,1.29),ylim=(-1.745,1.745))
    ax.axis('off')
    ax.axvline(0,lw=.52,color='#9199a4');ax.axhline(0,lw=.52,color='#9199a4')
    for t in [-1,0,1]:
        ax.plot([t,t],[-.038,.038],color='#aeb4bb',lw=.65)
        ax.text(t if t else -.095,-.076,('$%d$'%t),ha='center',va='top',
                color='white' if t!=1 else 'black',fontsize=8.5)
    for t,lab in [(-1,'$-i$'),(1,'$i$')]:
        ax.plot([-.038,.038],[t,t],color='#9199a4',lw=.6)
        ax.text(-.075,t,lab,ha='right',va='center',fontsize=8.5)
    ax.plot(.25,0,'o',color=crimson,ms=3.9,mec='white',mew=.6)
    ax.annotate('Cusp',(.25,.02),(.70,.32),color=crimson,fontsize=9,ha='left',
                arrowprops={'arrowstyle':'-','color':crimson,'lw':.73,'shrinkA':1})
    save(fig,'Figure_1')
def web():
    fig,axes=plt.subplots(1,2,figsize=(6.27,3.32))
    fig.subplots_adjust(left=.053,right=.989,bottom=.094,top=.91,wspace=.165)
    for ax,j in zip(axes,(1,4)):
        e=10**-j; c=.25+e
        z=np.array(orbit(j),float); n=len(z)-1
        mx=2.54
        ax.set_aspect('equal')
        ax.set(xlim=(-.015,mx),ylim=(-.014,mx),xticks=np.arange(0,2.51,.5),yticks=np.arange(0,2.51,.5))
        ax.tick_params(labelsize=7.2)
        ax.spines[['right','top']].set_visible(False)
        ax.set_title(r'$z_0 = 0\qquad\epsilon = '+str(e)+'$',fontsize=9.2,pad=5)
        ax.text(2.49,.09,'$x$',ha='right',color=axis,fontsize=10)
        ax.text(.07,2.4,'$y$',ha='left',color=axis,fontsize=10)
        x=np.linspace(0,z[-2]+.012,700)
        ax.plot(x,x*x+c,color=blue,lw=1.22)
        ax.plot([0,2.4],[0,2.4],color='#272e39',lw=.92)
        ax.text(1.79,1.58,r'$y=x$',fontsize=8.4)
        ax.plot(np.repeat(z[:-1],2),np.repeat(z,2)[1:-1],lw=.8,color=crimson)
        ax.scatter(z[:-1],z[1:],s=8,edgecolors='none',c=blue,zorder=5)
        ax.scatter(z[1:-1],z[1:-1],s=6,edgecolors='none',c=blue,zorder=5)
        ax.scatter([z[-2]],[z[-1]],s=12,c=crimson,edgecolors='none',zorder=6)
        # Original labeled coordinates of the first three corners and the last point.
        def mark(xy,at,txt,align='left'):
            ax.annotate('{'+txt+'}',xy,at,ha=align,va='center',fontsize=6.95,
                    arrowprops=dict(arrowstyle='-',color='#808899',lw=.54,shrinkB=2.0,shrinkA=1))
        mark((0,c),(.61,.087),'0, '+str(c))
        mark((c,c),(1.04,.39),str(c)+', '+str(c))
        mark((c,z[2]),(.055,1.23),str(c)+', '+format(z[2],'.4f'))
        mark((z[-2],z[-1]),(z[-2],2.424 if j==1 else 2.471),f'{z[-2]:.3f}, {z[-1]:.3f}','center')
    save(fig,'Figure_2')
def record(j,number):
    fig=plt.figure(figsize=(5.0,3.33))
    ax=fig.add_axes([.117,.153,.86,.746])
    z=np.array(orbit(j),float); n=len(z)-1
    # Preserve the original scatter plots, including the first output rather than the seed.
    ax.set_title(r'Iteration Value vs Iteration Number $\epsilon = '+str(10**-j)+'$',fontsize=11,pad=6)
    ax.set_xlabel('Iteration Number ($n$)',fontsize=10.6,labelpad=3)
    ax.set_ylabel('Iteration Value ($z$)',fontsize=10.6,labelpad=2)
    ax.set_ylim(0,4.2 if j==2 else 2.5)
    ax.set_xlim(0, {1:8.6,2:31,4:317}[j])
    ax.set_xticks({1:list(range(0,9,2)),2:list(range(0,31,5)),4:list(range(0,301,50))}[j])
    ax.set_yticks(np.arange(0,4.01 if j==2 else 2.51,.5))
    ax.grid(j==1,linestyle=':',color='#abb2bc',lw=.55) if j==1 else ax.grid(False)
    area={1:22,2:15,4:4}[j]
    ax.scatter(range(1,n),z[1:-1],s=area,color=blue,edgecolors='none',zorder=4)
    ax.scatter(n,z[-1],color=crimson,s=max(12,area),edgecolors='none',zorder=5)
    if j==1:
        ax.text(5.00,2.09,r'$z_{n+1}=z_n^2+0.25+\epsilon$',fontsize=9.0)
        tbl=ax.table(cellText=[[i,format(x,'.5f').rstrip('0')] for i,x in enumerate(z[1:],1)],
                 colLabels=['Iteration Number','Iteration Value'],colWidths=[.52,.48],
                 cellLoc='right',bbox=[.04,.459,.432,.495],zorder=9)
        tbl.auto_set_font_size(False);tbl.set_fontsize(6.8)
        for (r,col),cell in tbl.get_celld().items():
            cell.set_edgecolor(axis);cell.set_linewidth(.52)
            if r==0:cell.set_text_props(weight='bold',fontsize=6.35)
            else:cell.set_text_props(family='DejaVu Sans Mono')
            if r==8:cell.set_text_props(color=crimson)
    else:
        ax.axhline(.5,color=crimson,ls=(0,(3,2.4)),lw=.8,zorder=1)
    save(fig,f'Figure_{number}')
if __name__=='__main__':
    mandelbrot()
    web()
    for j,num in zip((1,2,4),(3,4,5)):record(j,num)
