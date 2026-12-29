"""Downloads Terrain Tiles elevation data into japan.npz and alps.npz (not committed)."""
import math,concurrent.futures as cf,urllib.request,io,sys
import numpy as np
from PIL import Image
def t(lon,lat,z): n=2**z; return (lon+180)/360*n,(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n
def grab(name,z,lon0,lon1,lat0,lat1):
    x0,y0=[int(v) for v in t(lon0,lat1,z)]; x1,y1=[int(v) for v in t(lon1,lat0,z)]
    A=np.zeros(((y1-y0+1)*256,(x1-x0+1)*256),np.float32)
    def f(p):
        x,y=p
        for k in range(3):
            try: b=urllib.request.urlopen(f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png",timeout=20).read(); break
            except Exception as e: err=e
        a=np.asarray(Image.open(io.BytesIO(b)).convert('RGB')).astype(np.float32); return x,y,a[...,0]*256+a[...,1]+a[...,2]/256-32768
    with cf.ThreadPoolExecutor(16) as ex:
        for x,y,a in ex.map(f,[(x,y) for x in range(x0,x1+1) for y in range(y0,y1+1)]): A[(y-y0)*256:(y-y0+1)*256,(x-x0)*256:(x-x0+1)*256]=a
    np.savez_compressed(name,A=A,meta=np.array([z,x0,y0])); print(name,A.shape,A.max())
grab('japan',7,128.6,146.2,30.6,45.8); grab('alps',10,137.0,139.3,35.1,37.1)
