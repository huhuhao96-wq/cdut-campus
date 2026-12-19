import bpy,sys,numpy as np
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent.resolve()))
from detail_track import angles
print([(s.name,s.users) for s in bpy.data.scenes])
assert len(bpy.data.scenes)==3
sc,day,detail=sorted(bpy.data.scenes,key=lambda sc:sc.name)
for s in (sc,day,detail):
    print(s.name,s.camera.name,s.frame_end,s.frame_current,len(s.timeline_markers))
    assert sum(o.type=='MESH' for o in s.objects)==1335
    assert not bpy.data.sounds
    assert all(im.packed_file for im in bpy.data.images if im.source=='FILE')
    assert ('08   Night illumination' in s.collection.children)==(s==sc)
assert bpy.context.scene==sc and day.camera==sc.camera and detail.camera!=day.camera
assert len(detail.timeline_markers)==3 and len(sc.timeline_markers)>10
assert detail.frame_end==450 and detail.render.resolution_x==1440 and detail.render.resolution_y==1920
bpy.context.window.scene=detail
for n in range(450):
    detail.frame_set(n+1)
    x,y,z,a,b,r,fov=angles((n+.5)/30)
    a,b=np.radians([a,b])
    camera=detail.camera.evaluated_get(bpy.context.evaluated_depsgraph_get())
    C=np.array(camera.matrix_world)
    assert np.linalg.norm(C[:3,3]-[x,-y,z])<.001,(n,C[:3,3],(x,-y,z),detail.frame_current,bpy.context.scene.name,detail.camera.animation_data.action.fcurves[0].evaluate(n+1))
    assert np.linalg.norm(-C[:3,2]-[np.cos(a)*np.cos(b),-np.sin(a)*np.cos(b),np.sin(b)])<.0005
    assert abs(camera.data.lens-18/np.tan(np.radians(fov*.5)))<.0001
print('450/450 camera poses validated')
