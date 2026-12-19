from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent/'build')
import numpy as np
flight=np.load('flight.npy')[:,:3];src=np.load('stage.npz')
# Continuous line vs triangle check for every camera segment including motion between frames.
issues=[]
for k in src.files:
    v=src[k][:,:12].reshape(-1,4,3)
    low=v.min(axis=1);high=v.max(axis=1)
    aa=low.min(axis=0);bb=high.max(axis=0)
    g=np.where(((np.maximum(flight[1:],flight[:-1])>=aa)&(np.minimum(flight[1:],flight[:-1])<=bb)).all(axis=1))[0]
    for i in g:
        a=flight[i];b=flight[i+1];d=b-a
        keep=(low[:,0]<=max(a[0],b[0]))&(high[:,0]>=min(a[0],b[0]))&(low[:,1]<=max(a[1],b[1]))&(high[:,1]>=min(a[1],b[1]))&(low[:,2]<=max(a[2],b[2]))&(high[:,2]>=min(a[2],b[2]))
        if not keep.any():continue
        for q in v[keep]:
            for ii,jj in [(1,2),(2,3)]:
                mat=np.stack((q[ii]-q[0],q[jj]-q[0],-d),1)
                if abs(np.linalg.det(mat))<1e-10:continue
                u,t,s=np.linalg.solve(mat,a-q[0])
                if u>=0 and t>=0 and u+t<=1 and 0<=s<=1:issues.append((i,k))
print('path contacts',len(issues),issues[:15]);print('minimum height',flight[:,2].min())
