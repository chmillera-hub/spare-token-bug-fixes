import numpy as np, glob, json, pandas as pd
from screen import test
def shape(file):
 d=json.load(open(file));p=np.array(d['points']).reshape(-1,2,3).mean(axis=1)
 x=p-p.mean(0);Q=np.linalg.svd(x,full_matrices=False)[2];u,v,z=(x@Q.T).T
 a,b,c=np.linalg.lstsq(np.array([2*u,2*v,np.ones(len(u))]).T,u*u+v*v,rcond=None)[0]
 radius=np.sqrt(c+a*a+b*b)
 radial=np.hypot(u-a,v-b)
 theta=np.unwrap(np.arctan2(v-b,u-a).tolist()+[np.arctan2(v[0]-b,u[0]-a)])
 wind=int(round((theta[-1]-theta[0])/(np.pi*2)))
 return dict(mesh=file[5:-5],oneBoundary=d['rev'],radius=radius,spread=np.sqrt(np.mean((radial-radius)**2+z**2)),wind=wind,intersections=test(file)[1])
if __name__=='__main__':
 df=pd.DataFrame([shape(f) for f in sorted(glob.glob('mesh/*.json'))]);df.to_csv('computed-fit.csv',index=False)
 if len(df):print(df.round(4).tail(18).to_string(index=False))
