"""Summarize matched runs and render deterministic vector figures."""
import csv
import numpy as np
from simulate import HERE, MODES, CASES, TRIALS, field, run


def summarize():
    with open(HERE/'trials.csv') as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == len(MODES)*len(CASES)*TRIALS
    with open(HERE/'summary.csv','w',newline='') as f:
        out = csv.writer(f, lineterminator='\n')
        out.writerow(['case','mode','median_t90','median_speed_vs_fixed',
                      'shared_saving_pct_p05','shared_saving_pct_median',
                      'shared_saving_pct_p95','shared_wins'])
        for c in CASES:
            times = {}
            for mode in MODES:
                group = [r for r in rows if r['case']==c and r['mode']==mode]
                assert [int(r['seed']) for r in group] == list(range(TRIALS))
                times[mode] = np.array([float(r['t90']) for r in group])
            for m, t in times.items():
                savings = 100*(1-times['shared']/t)
                out.writerow([c,m,round(np.median(t)),round(np.median(times['fixed']/t),4),
                              *np.round(np.percentile(savings,[5,50,95]),3),int(sum(savings>0))])
                assert np.all(t >= times['ceiling']-1e-6)
                assert np.all(t <= times['fixed']+1e-6)
            if c == 'main':
                main = times
    return main


def svg(name, w, h, parts):
    (HERE/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">\n'
        '<rect width="100%" height="100%" rx="16" fill="#0b1b2c"/>\n'
        '<g font-family="Arial, sans-serif" fill="#edf5ff">\n'+'\n'.join(parts)+'</g></svg>\n')


def label(x,y,size,string,align='start',color='#edf5ff'):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{align}">{string}</text>'


def maps():
    world = field(0)
    parts = [label(32,44,26,'Reach after 80,000 years'),label(32,77,18,'Same 709 destinations  /  seed 0  /  center is the launch site',color='#b2c5de')]
    for col,(mode,title,color) in enumerate([('fixed','Fixed designs','#ffbf75'),
                                              ('shared','Shared research','#52e1c3')]):
        cx,cy = 240+456*col,330
        reached = run(world,mode,CASES['main']) <= 80000
        for r in [66,132,198]:
            parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#29435a"/>')
        for (x,y),on in zip(world[0],reached):
            parts.append(f'<circle cx="{cx+.132*x:.2f}" cy="{cy+.132*y:.2f}" r="{4 if on else 2.4}" fill="{color if on else "#647a91"}"/>')
        parts += [f'<circle cx="{cx}" cy="{cy}" r="6" fill="white" stroke="#0b1b2c" stroke-width="2"/>',
                  label(cx,578,24,f'{title}  ·  {reached.mean():.0%}', 'middle',color)]
    parts.append(label(468,629,18,'Faint dots are unreached. Rings are 500 light-years apart.','middle','#b2c5de'))
    svg('spread.svg',936,658,parts)


def bars(times):
    parts = [label(32,45,26,'Years to reach 90% of destinations'),
             label(32,79,18,'Median across 100 layouts  /  thin lines span the 5th to 95th percentiles',color='#b2c5de')]
    names = ['Fixed designs','Home lab only','Inherited designs','Slow couriers','Via home','Direct sharing','All upgrades at start']
    for i,(m,title) in enumerate(zip(MODES,names)):
        y = 133+54*i
        a,b,c = np.percentile(times[m],[5,50,95])
        x = 250
        k = .0032
        col = {'fixed':'#ffbf75','shared':'#52e1c3'}.get(m,'#87aada')
        parts.extend([label(32,y+7,20,title),
            f'<rect x="{x}" y="{y-10}" width="{k*b:.2f}" height="20" rx="3" fill="{col}"/>',
            f'<path d="M{x+k*a:.2f} {y} H{x+k*c:.2f} M{x+k*a:.2f} {y-6}v12 M{x+k*c:.2f} {y-6}v12" stroke="#fff" stroke-width="2"/>',
            label(898,y+7,20,f'{b:,.0f}','end')])
    svg('times.svg',936,508,parts)


if __name__ == '__main__':
    bars(summarize())
    maps()
