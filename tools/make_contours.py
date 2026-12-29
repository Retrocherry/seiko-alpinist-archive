"""Real contour maps. Run tools/fetch_terrain.py first (needs numpy, contourpy, pillow)."""
import math,json,sys,re
import numpy as np, contourpy
from PIL import Image
def gauss(a,s):
    r=int(3*s)+1;k=np.exp(-np.arange(-r,r+1)**2/(2*s*s));k/=k.sum()
    a=np.apply_along_axis(lambda v:np.convolve(np.pad(v,r,'edge'),k,'valid'),0,a)
    return np.apply_along_axis(lambda v:np.convolve(np.pad(v,r,'edge'),k,'valid'),1,a)
def rdp(p,e):
    keep=np.zeros(len(p),bool);keep[0]=keep[-1]=True;st=[(0,len(p)-1)]
    while st:
        a,b=st.pop()
        if b-a<2: continue
        d=p[b]-p[a];n=np.hypot(*d);q=p[a+1:b]-p[a]
        h=np.abs(d[0]*q[:,1]-d[1]*q[:,0])/n if n>1e-9 else np.hypot(q[:,0],q[:,1])
        i=int(h.argmax())
        if h[i]>e: i+=a+1;keep[i]=True;st+=[(a,i),(i,b)]
    return p[keep]
def run(name,levels,sig,eps,minlen,W):
    d=np.load(name+'.npz');A=d['A'];z,x0,y0=[int(v) for v in d['meta']]
    A=np.where(A<0,-30,A);B=gauss(A,sig);sc=W/A.shape[1]
    out={}
    g=contourpy.contour_generator(z=B)
    for L in levels:
        s=''
        for ln in g.lines(L):
            ln=ln*sc
            if np.hypot(*np.diff(ln,axis=0).T).sum()<minlen: continue
            if name=='japan':
                # drop Korea / Russia (west of 129.2E at lat>34.7, NW mainland, Kurils/Sakhalin)
                n=2**z;lon=(ln[:,0].mean()/sc/256+x0)/n*360-180;ym=(ln[:,1].mean()/sc/256+y0)/n
                lat=math.degrees(math.atan(math.sinh(math.pi*(1-2*ym))))
                if (lon<129.75 and lat>34.75) or (lat>37.2 and lon<137.0) or lat>45.55 or (lon>145.4 and lat>43.6) : continue
            p=rdp(ln,eps); 
            cl=np.allclose(ln[0],ln[-1])
            q=np.round(p,1);s+='M'+' '.join(f'{a:g},{b:g}' for a,b in q)+('Z' if cl else '')
        out[L]=s
    H=round(A.shape[0]*sc,1)
    return dict(w=W,h=H,z=z,x0=x0,y0=y0,c=out)
j=run('japan',[1,250,500,1000,1500,2000,2500,3000],1.6,.35,9,1000)
a=run('alps',[500,1000,1500,2000,2500,3000],3.0,.3,10,1000)
for n,m in (('japan',j),('alps',a)): print(n,m['h'],{k:len(v) for k,v in m['c'].items()})
O={1:1,250:.23,500:.32,1000:.49,1500:.67,2000:.9,2500:1,3000:1}
for n,m in (('japan',j),('alps',a)):
    body=''.join(f'<path d="{v}" stroke-width="{1.3 if k==1 else .6}" stroke="#000" stroke-opacity="{O[k]}"/>' for k,v in m['c'].items() if v)
    open(f'assets/map/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {m["w"]} {m["h"]}" fill="none">{body}</svg>')
json.dump({n:{k:m[k] for k in('w','h','z','x0','y0')} for n,m in (('japan',j),('alps',a))},open('data/terrain.json','w'))
