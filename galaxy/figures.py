"""Render the projected fronts, campaign timing, fleet tradeoff and social card."""
from pathlib import Path
import csv, gzip, math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from run import Case, cost

ROOT = Path(__file__).resolve().parent
BG, FG, DIM, MINT, GOLD, SKY = '#0b1b2c', '#f3f8ff', '#bad0e3', '#54e0c2', '#ffbd74', '#81baff'
plt.rcParams.update({'font.family':'DejaVu Sans', 'text.color':FG, 'axes.facecolor':BG,
                     'figure.facecolor':BG, 'font.size':14, 'axes.labelcolor':DIM,
                     'xtick.color':DIM, 'ytick.color':DIM, 'axes.edgecolor':BG})
with (ROOT / 'summary.csv').open() as f:
    summary = {r['scenario']:r for r in csv.DictReader(f) if r['L']=='90'}


def median(key):
    return float(summary[key]['median_Myr'])


def title(fig, heading, detail):
    fig.text(.05, .90, heading, fontsize=20, weight='bold')
    fig.text(.05, .835, detail, color=DIM, fontsize=13)


def save(fig, name, dpi=160):
    fig.savefig(ROOT / name, dpi=dpi, metadata={'Software':'renkernel'})
    plt.close(fig)


def fronts():
    keys = ['no_upgrade','reference','n10_p1']
    records = {k:[] for k in keys}
    with gzip.open(ROOT/'trials.csv.gz','rt') as f:
        for row in csv.DictReader(f):
            key = row['scenario']
            if key in records and row['L']=='90' and row['T90_Myr']!='inf':
                records[key].append(row)
    fig = plt.figure(figsize=(10,5.7))
    title(fig, 'Four million years after departure', 'Projected reach from Earth  /  each disk spans 100,000 light-years')
    for i,(key,label,color) in enumerate(zip(keys,['Fixed engine','Faster engine','Faster engine'],[SKY,GOLD,MINT])):
        # Median radial extent at four million years among successful trials.
        def extent(row):
            b,d = float(row['early_speed_c']),float(row['late_speed_c'])
            t = 4e6 if key=='no_upgrade' else 1e6/(1-b)
            return (b*t+d*(4e6-t))/1000
        r = np.median([extent(row) for row in records[key]])
        x = (i+.5)/3
        ax = fig.add_axes([x-.15,.274,.30,.53], aspect='equal')
        ax.set(xlim=(-52,52), ylim=(-52,52))
        ax.axis('off')
        disk = ax.add_patch(Circle((0,0),50,color='#223b51'))
        for radius in [20,35,50]:
            ax.add_patch(Circle((0,0),radius,fill=False,color='#52677c',lw=1))
        for fill in [True,False]:
            arc = ax.add_patch(Circle((26,0),r,fill=fill,color=color,lw=2,alpha=.42 if fill else 1))
            arc.set_clip_path(disk)
        ax.scatter([0],[0],s=65,c=FG,marker='+')
        ax.scatter([26],[0],s=55,c=FG,edgecolors=BG)
        fig.text(x,.235,label,ha='center',weight='bold',color=color,fontsize=15)
        fig.text(x,.178,('10' if i==2 else '100')+' per target',ha='center')
        fig.text(x,.119,f'{r:.1f}k ly radius',ha='center',color=color)
    fig.text(.5,.036,'●  Earth      +  Galactic center      Shading shows extent, including local gaps.',color=DIM,ha='center',fontsize=12)
    save(fig,'fronts.png')


def timing():
    fig = plt.figure(figsize=(10,5.5))
    title(fig,'Where the years go on a 10-light-year hop','600 probes  /  100 tonnes each  /  1 TW available for the fleet')
    ax = fig.add_axes([.16,.20,.80,.56])
    for y,v in [(1,.01),(0,.03)]:
        delay = cost(Case(),v)[-1]
        x = 0
        for value,color in zip([100,delay-100,10/v],[SKY,GOLD,MINT]):
            ax.barh(y,value,left=x,height=.53,color=color)
            ax.text(x+value/2,y,f'{value:,.0f}',ha='center',va='center',color=BG,fontsize=13,weight='bold')
            x+=value
        ax.text(x+18,y,f'{x:,.0f} yr',va='center',fontsize=13)
    ax.set(xlim=(0,1360),ylim=(-.52,1.52),yticks=[0,1],yticklabels=['3% of c','1% of c'],xticks=[])
    ax.tick_params(length=0)
    for x,text,color in [(.07,'■  Site setup',SKY),(.31,'■  Energy and fabrication',GOLD),(.76,'■  Flight',MINT)]:
        fig.text(x,.09,text,color=color,fontsize=14)
    save(fig,'timing.png')


def fleets():
    fig = plt.figure(figsize=(10,6.8))
    title(fig,'How many probes should a colony send?', '1 TW per colony  /  300 trials per fleet size  /  six destinations')
    ns = [1,2,3,4,5,6,8,10,20,50,100,200]
    x = np.arange(len(ns))
    rows = [summary[f'n{n}_p1'] for n in ns]
    for index,(bottom,values,caption,color) in enumerate([
            (.535,[100*int(r['successes'])/300 for r in rows],'Share reaching the target (%)',SKY),
            (.145,[float(r['median_Myr'] or 'nan') for r in rows],'Median time among successes (millions of years)',MINT)]):
        ax = fig.add_axes([.092,bottom,.86,.205])
        ax.set_axisbelow(True)
        ax.grid(axis='y',alpha=.16)
        ax.bar(x,values,color=color,width=.7)
        ax.set(xlim=(-.65,len(ns)-.35),ylim=(0,115 if not index else 12.5),
               yticks=[0,50,100] if not index else [0,5,10],xticks=x,xticklabels=ns)
        ax.tick_params(length=0,labelsize=12)
        ax.set_title(caption,loc='left',color=color,pad=10,fontsize=14,weight='bold')
        for j in [2,7,10]:
            ax.text(j,values[j]+(.35 if index else 3),f'{values[j]:.2f}' if index else f'{values[j]:.1f}%',ha='center',fontsize=11)
        if index:
            ax.text(.5,1,'None',ha='center',color=DIM,fontsize=11)
    fig.text(.5,.04,'Probes per destination  /  selected fleet sizes',ha='center',color=DIM)
    save(fig,'fleets.png')


def preview():
    fig = plt.figure(figsize=(12,6.3))
    fig.text(.06,.86,'INTERSTELLAR RESEARCH    /    01',color=MINT,size=17,weight='bold')
    fig.text(.06,.67,'Can blueprints outrun starships?',size=37,weight='bold')
    fig.text(.06,.55,'Time to reach 90% of a model Milky Way disk',color=DIM,size=23)
    for y,key,label,color in [(.34,'reference','100 probes per target',GOLD),(.18,'n10_p1','10 probes per target',MINT)]:
        value=median(key)
        fig.text(.06,y,label,size=18)
        fig.add_artist(plt.Rectangle((.395,y-.006),value*.055,.052,color=color))
        fig.text(.81,y,f'{value:.2f} Myr',size=19,color=color,weight='bold')
    fig.text(.06,.053,'Conditional medians   /   1 TW per colony   /   renkernel',color=DIM,size=14)
    save(fig,'../preview.png',100)


if __name__=='__main__':
    fronts()
    timing()
    fleets()
    preview()
