import bpy,numpy as np,os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent / "build")
sc=bpy.context.scene
flight=np.load('flight.npy')
pErr=[];dirErr=[]
for i in range(0,1237,3):
    sc.frame_set(i+1)
    cam=sc.camera
    T=np.array(cam.matrix_world)
    pErr.append(np.linalg.norm(T[:3,3]*[1,-1,1]-flight[i,:3]))
    dirErr.append(np.linalg.norm(-T[:3,2]*[1,-1,1]-flight[i,3:6]))
print(len(sc.objects),'objects,',sum(obj.type=='MESH' for obj in sc.objects),'meshes,',sc.frame_end,'frames,',(sc.render.resolution_x,sc.render.resolution_y))
print('Max sampled difference',np.max(pErr),np.max(dirErr))
print('Packed',[(x.name,bool(x.packed_file)) for x in bpy.data.images if x.source=='FILE'])
assert max(pErr)<.002 and max(dirErr)<.002
