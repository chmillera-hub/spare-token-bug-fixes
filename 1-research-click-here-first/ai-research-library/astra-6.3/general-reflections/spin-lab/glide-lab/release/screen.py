import numpy as np, json,glob,os
# Strict transverse edge-through-triangle crossings only.
def tr(A,B):
 e=B[:,1]-B[:,0];f=B[:,2]-B[:,0];norm=np.cross(e,f)
 def dot(a,b):return np.sum(a*b,axis=1)
 hit=np.zeros(len(A),bool)
 for j in range(3):
  v=A[:,j]-B[:,0];d=A[:,(j+1)%3]-A[:,j]
  det=dot(d,norm)
  det[np.abs(det)<1e-12]=np.nan
  t=-dot(v,norm)/det
  p=dot(d,np.cross(v,f))/det
  q=dot(d,np.cross(e,v))/det
  hit|=(t>1e-7)&(t<1-1e-7)&(p>1e-7)&(q>1e-7)&(p+q<1-1e-7)
 return hit
def panels(P,Q):return np.concatenate((np.stack([P[:,0],P[:,1],Q[:,0]],1),np.stack([Q[:,0],P[:,1],Q[:,1]],1)))
def check(A,B,same=False):
 i,j=np.where((A.max(1)[:,None,:]>=B.min(1)[None,:,:]).all(-1)&(A.min(1)[:,None,:]<=B.max(1)[None,:,:]).all(-1))
 if same:i,j=i[i<j],j[i<j]
 h=tr(A[i],B[j])|tr(B[j],A[i])
 return h.sum()
u=np.linspace(0,np.pi*2,385);w=np.array([-.44,.44])[:,None]
rho=1+w*np.cos(u/2);p=np.stack([rho*np.cos(u),rho*np.sin(u),w*np.sin(u/2)],axis=-1).transpose(1,0,2)
B=panels(p[:-1],p[1:])
def test(name):
 d=json.load(open(name));v=np.array(d['points']).reshape(-1,2,3)
 A=panels(v,np.concatenate((v[1:],v[:1,::-1] if d['rev'] else v[:1])))
 guide=B
 if d.get("wall"):
  wall=np.stack([np.broadcast_to(np.cos(u),rho.shape),np.broadcast_to(np.sin(u),rho.shape),np.broadcast_to(w,rho.shape)],axis=-1).transpose(1,0,2)
  guide=panels(wall[:-1],wall[1:])
 mid=v.mean(axis=1)
 angles=np.unwrap(np.arctan2(mid[:,1],mid[:,0]).tolist()+[np.arctan2(mid[0,1],mid[0,0])])
 winding=round((angles[-1]-angles[0])/(2*np.pi))
 return int(d['rev']),int(check(A,A,True)),int(check(A,guide)) if not d['free'] else 0,winding
if __name__=='__main__':
 print('mesh reversed self_crossings guide_crossings axis_winding')
 for name in sorted(glob.glob('mesh/*.json')):print(name,*test(name))
