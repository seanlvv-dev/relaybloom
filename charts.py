"""Seeded booth chart compiler. Build once with Python 3.9+; the kiosk needs no Python."""
from collections import Counter
from pathlib import Path
import json,random,sys
ROOT=Path(__file__).resolve().parent
def compile_chart(seed):
    """Pick the most balanced of 128 legal two-lane courses under a deterministic seed."""
    rnd=random.Random(seed)
    def quality(route):
        rest = [j-i for j in range(1,len(route)) for i in [max((k for k in range(j) if route[k]==route[j]),default=-1)]]
        adj=Counter(zip(route,route[1:]))
        repeats=sum(1 for x,y in zip(route,route[1:]) if x==y)
        return (abs(6-repeats),max(rest),abs(adj[(0,0)]-adj[(1,1)]))
    pool=[]
    while len(pool)<128:
        seq=[0,1]*10
        rnd.shuffle(seq)
        if not any(a==b==c for a,b,c in zip(seq,seq[1:],seq[2:])):pool.append(seq)
    route=min(pool,key=quality)
    # Fans at both physical pads get five hits in each half.
    if sum(route[:10])!=5:
        route=min((seq for seq in pool if sum(seq[:10])==5),key=quality)
    at=1600
    course=[]
    for i,lane in enumerate(route):
        course.append([at,lane])
        at+=[1090,940,840,740][i//5]
    assert at<20000
    assert all(sum(route[i:i+10])==5 for i in (0,10))
    assert sum(lane for _,lane in course)==10
    return course
def build():
    seed=int(sys.argv[1]) if len(sys.argv)>1 else 27
    tests=[compile_chart(k) for k in range(32)]
    assert all(a==compile_chart(s) for s,a in enumerate(tests))
    rounds=[compile_chart(seed+i) for i in range(4)]
    output=ROOT/'course.js'
    output.write_text('const rounds='+json.dumps(rounds,separators=(',',':'))+';\n',encoding='utf8')
    print('PASS: 32 seeded fairness, reachability and replay checks. Wrote four 20-note courses, starting at seed',seed)
if __name__=='__main__':build()
