"""Generate figures for the industrial delivery and expansion experiments."""
import csv
import numpy as np
from figures import panel, HERE, plt, PercentFormatter, navy, teal, gold, muted, blue

def read(name):
    with (HERE/name).open() as f:
        return list(csv.DictReader(f))

def draw():
    data=[r for r in read('missions.csv') if r['case']=='reference']
    x=np.array([float(r['beta'])*100 for r in data])
    fig=panel('The missing machine','Same energy budget  /  ten essential cargo types  /  2.5 million light-years')
    ax=fig.add_axes([.10,.24,.83,.42])
    for i,(field,label,color) in enumerate([('any_eligible','One or more usable shipments',gold),('complete_kit','All ten types delivered',teal)]):
        y=np.array([float(r[field]) for r in data])
        ax.plot(x,y,color=color,lw=3)
        at=(x==10)|(x==15)
        ax.scatter(x[at],y[at],color=color,s=95,zorder=4,edgecolors=navy)
        fig.text(.10+i*.47,.71,label,color=color,weight='bold',fontsize=16)
    for v in (10,15):
        ax.axvline(v,color=muted,lw=1,ls=':')
    ax.set(xlim=(0,30),ylim=(-.02,.8),yticks=np.arange(0,.81,.2))
    ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    ax.set_xlabel('Cruise speed (% of light speed)',color=muted,labelpad=10)
    ax.grid(axis='y',color='#29455e')
    fig.text(.055,.04,'Dots compare 10% and 15% of light speed. Small steps reflect whole sets of ships.',color=muted,fontsize=14)
    fig.savefig(HERE/'delivery.png',dpi=150)
    fig.savefig(HERE/'preview.png',dpi=100)
    plt.close(fig)
    data=[r for r in read('reach.csv') if float(r['first_launch_Gyr_ago'])==5 and float(r['beta'])==.1]
    fig=panel('What five billion years buys','Illustrative radius today  /  10% of light speed  /  five million light-years per hop')
    for i,r in enumerate(data):
        h=.65-.14*i
        value=float(r['today_Mly'])
        wait=int(r['wait_Myr'])
        fig.text(.055,h,'No delay' if not wait else f'{wait} million years',fontsize=18)
        fig.add_artist(plt.Rectangle((.31,h-.006),.50*value/610,.044,facecolor=teal if i else blue))
        fig.text(.93,h,f'{value:.0f}',ha='right',weight='bold',fontsize=20)
    fig.text(.055,.11,'Delay per stop',color=muted,fontsize=16)
    fig.text(.93,.11,'Radius in millions of light-years',color=muted,fontsize=16,ha='right')
    fig.savefig(HERE/'reach.png',dpi=150)
    plt.close(fig)

if __name__=='__main__':
    draw()
