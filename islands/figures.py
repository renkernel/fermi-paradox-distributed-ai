"""Draw the article's figures directly from the reliability model."""
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
from fleet import success, HERE, FLEET

navy, white, muted, gold, teal, blue = '#0b1b2c','#f5f7ff','#c0d0e3','#ffc175','#5be5c8','#91b8fa'
plt.rcParams.update({'figure.facecolor':navy, 'axes.facecolor':navy,'text.color':white,
                     'xtick.color':muted,'ytick.color':muted,'font.size':15,
                     'axes.spines.top':False,'axes.spines.right':False,
                     'axes.spines.left':False,'axes.spines.bottom':False})
def panel(title,subtitle):
    fig = plt.figure(figsize=(12,6.3),dpi=100)
    fig.text(.055,.88,title,fontsize=27,weight='bold')
    fig.text(.055,.808,subtitle,fontsize=16,color=muted)
    return fig

def draw():
    fig=panel('A trillion probes, three ways to fail',
              'Chance that at least one arrives  /  90% repair success  /  unlimited spare parts')
    ax=fig.add_axes([.10,.24,.84,.42])
    x=np.arange(0,401)
    for i,(g,f,label,color) in enumerate([(1,0,'Independent losses',teal),
        (1000,.25,'1,000 designs',blue),(1,.25,'One shared design',gold)]):
        y=[success(t,FLEET,g,.9,None,f) for t in x]
        ax.plot(x,y,lw=3.6,color=color,ls=['-','--','-'][i])
        ax.scatter([250],[y[250]],s=95,color=color,zorder=9,edgecolors=navy)
        fig.text(.10+.288*i,.71,label,fontsize=16,color=color,weight='bold')
    ax.set(xlim=(0,400),ylim=(-.025,1.025),xticks=np.arange(0,401,50),yticks=np.arange(0,1.01,.25))
    ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    ax.grid(axis='y',color='#29455e')
    ax.axvline(250,color=muted,lw=1.5,ls=':')
    ax.set_xlabel('Uninterrupted flight time (millions of years)',color=white,labelpad=10)
    fig.text(.055,.045,'Dots mark a 250-million-year crossing. Shared designs have 25% of fatal risk in common.',color=muted,fontsize=14)
    fig.savefig(HERE/'crossing.png',dpi=160)
    plt.close(fig)
    fig=panel('When does the repair shop run dry?',
              'A trillion probes  /  250 million years  /  90% repair success per fault')
    ax=fig.add_axes([.10,.24,.84,.42])
    x=np.arange(160,261)
    for i,(g,f,label,color) in enumerate([(1,0,'Independent losses',teal),
        (1000,.25,'1,000 designs',blue),(1,.25,'One shared design',gold)]):
        y=[success(250,FLEET,g,.9,k,f) for k in x]
        ax.plot(x,y,lw=3.6,color=color)
        ax.scatter([200],[y[40]],s=95,color=color,zorder=9,edgecolors=navy)
        fig.text(.10+.288*i,.71,label,fontsize=16,color=color,weight='bold')
    ax.set(xlim=(160,260),ylim=(-.025,1.025),xticks=np.arange(160,261,10),yticks=np.arange(0,1.01,.25))
    ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    ax.grid(axis='y',color='#29455e')
    ax.axvline(200,color=muted,lw=1.5,ls=':')
    ax.set_xlabel('Maximum repairs per probe',color=white,labelpad=10)
    fig.text(.055,.045,'At least one arrival is enough. Extra parts cannot fix failures shared by an entire design.',color=muted,fontsize=14)
    fig.savefig(HERE/'repairs.png',dpi=160)
    plt.close(fig)
    fig=panel('Islands of Intelligence','Could a trillion self-repairing probes cross the gap between galaxies?')
    for i,(g,f,label,c) in enumerate([(1,0,'Independent losses',teal),(1000,.25,'1,000 designs',blue),(1,.25,'One shared design',gold)]):
        v=success(250,FLEET,g,.9,None,f)
        h=.61-.165*i
        fig.text(.055,h,label,fontsize=20)
        fig.text(.94,h,format(v,['.4%','.1%','.3%'][i]),ha='right',color=c,fontsize=23,weight='bold')
        for width,col in [(1,'#274059'),(v,c)]:
            fig.add_artist(plt.Rectangle((.055,h-.062),.885*width,.028,facecolor=col))
    fig.text(.055,.08,'Modeled chance of at least one arrival  /  250 million years  /  90% repair success',color=muted,fontsize=16)
    fig.savefig(HERE/'preview.png')
    plt.close(fig)

if __name__ == '__main__':
    draw()
