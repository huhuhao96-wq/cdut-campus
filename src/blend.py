import bpy,sys,os,math,numpy as np
from pathlib import Path
from mathutils import Vector,Matrix
os.chdir(Path(__file__).resolve().parent / 'build')
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.name='成都理工大学 | 成都校区'
sc.render.engine='CYCLES';sc.cycles.samples=4;sc.cycles.use_denoising=True
sc.render.resolution_x=1920;sc.render.resolution_y=1080;sc.render.resolution_percentage=100;sc.render.fps=30
sc.frame_start=1;sc.frame_end=1237
sc.world=bpy.data.worlds.new('Blue hour')
sc.world.use_nodes=True;bg=sc.world.node_tree.nodes.get('Background')
bg.inputs[0].default_value=(.045,.086,.21,1);bg.inputs[1].default_value=.5
sc.view_settings.view_transform='AgX'
sc['credits']='OpenFreeMap / OpenMapTiles / © OpenStreetMap contributors, ODbL 1.0 https://openstreetmap.org/copyright'
sc.unit_settings.system='METRIC';sc.unit_settings.scale_length=1.0
sc['scope']='Illustrative reconstruction. Motion and lighting designed for film. MP4 uses a separate GLSL renderer.'
def coll(name):
    c=bpy.data.collections.new(name);sc.collection.children.link(c);return c
lightset=coll('08   Night illumination');camset=coll('09   Camera')
def illum(name,typ,p,col,energy,width):
    ls=bpy.data.lights.new(name,type=typ);ls.color=col;ls.energy=energy
    if typ=='POINT':ls.shadow_soft_size=width
    obj=bpy.data.objects.new(name,ls);lightset.objects.link(obj);obj.location=p;return obj
sun=illum('Moon','SUN',(0,0,100),(.49,.636,1),.82,0)
sun.rotation_euler=(.47,.31,1.43)
halos=np.load('glow.npy')
for x,y,z,w,*c in halos:
    if not (-342<x<1460 and -280<y<500) or z>26:continue
    o=illum('Path light','POINT',(x,-y,z-.43),(1,.614,.249) if z<16 else (.771,.9,1),210 if z<16 else 9400,.6 if z<16 else 2)
    o.data.use_shadow=False
for x,y,z in [(-342,-24,9),(-342,0,9),(1,-13,9),(84,-12,11),(72,22,9)]:
    illum('Wall washer','POINT',(x,-y,z),(1,.64,.32),1660,2)
mats={}
def material(k):
    if k in mats:return mats[k]
    mat=bpy.data.materials.new(['Stone','Classrooms','Curtain wall','Skyline','Paving','Street','Turf','Luminous','Ashlar','Canopy','Yanhu','Engraving','Athletics','Steel','Roof','Bark','Wood'][k])
    mat.use_nodes=True;T=mat.node_tree;link=T.links.new;N=T.nodes.new
    shader=T.nodes.get('Principled BSDF');shader.inputs['Roughness'].default_value=.14 if k==10 else .63
    a=N('ShaderNodeVertexColor');a.layer_name='Surface';a.location=(-550,295)
    link(a.outputs[0],shader.inputs['Base Color'])
    if k in [1,2,3,9,11,12]:
        tex=N('ShaderNodeTexImage');tex.location=(-540,-155)
        tex.image=bpy.data.images.load(os.path.abspath({1:'room.png',2:'room.png',3:'city.png',9:'leaves.png',11:'title.png',12:'track.png'}[k]),check_existing=True)
        if k in [11,9]:
            thresh=N('ShaderNodeMath');thresh.operation='GREATER_THAN';thresh.location=(-210,-124);thresh.inputs[1].default_value=.046
            link(tex.outputs[0],thresh.inputs[0]);link(thresh.outputs[0],shader.inputs['Alpha'])
        elif k==12:link(tex.outputs[0],shader.inputs['Base Color'])
        else:
            link(tex.outputs[0],shader.inputs['Emission Color']);shader.inputs['Emission Strength'].default_value=1.8 if k!=3 else .84
    if k in [7,11]:
        link(a.outputs[0],shader.inputs['Emission Color']);shader.inputs['Emission Strength'].default_value=3 if k==11 else 2
    if k==10:shader.inputs['Metallic'].default_value=.7
    mats[k]=mat;return mat
groups={};data={};src=np.load('mesh.npz')
for key in src.files:
    name,num=key.split('@');k=int(num)
    if name not in groups:groups[name]=coll(name)
    buf=src[key];n=len(buf);v=buf[:,:12].reshape(-1,3).copy();v[:,1]*=-1
    # Nonplanar branches keep their custom UVs. Roof triangles use three loops.
    faces=np.arange(n*4).reshape(-1,4)
    if k in [10,14] or np.any(np.all(v[::4]==v[3::4],axis=1)):
        faces=[f[:3] if np.all(v[f[0]]==v[f[3]]) else f for f in faces.tolist()]
    else:faces=faces.tolist()
    mesh=bpy.data.meshes.new(name+' '+num)
    mesh.from_pydata(v.tolist(),[],faces);mesh.update()
    obj=bpy.data.objects.new(name+' | '+material(k).name,mesh);groups[name].objects.link(obj);mesh.materials.append(material(k))
    obj["material_group"]=k
    if name.startswith("03b") and k==13:
        special=material(13).copy();special.name="群雕 · 银灰金属"
        sh=special.node_tree.nodes.get('Principled BSDF')
        sh.inputs['Metallic'].default_value=.836;sh.inputs['Roughness'].default_value=.263
        mesh.materials[0]=special
    if " · " in name:
        obj["location_source"]="OpenFreeMap / OpenStreetMap contributors"
    if k==11: obj.color=(1,.61,.04,1)
    vert=mesh.color_attributes.new(name='Surface',type='FLOAT_COLOR',domain='POINT')
    colors=np.ones((n,4),'f');colors[:,:3]=np.minimum(1,buf[:,12:15])**2.1
    vert.data.foreach_set('color',np.repeat(colors,4,axis=0).ravel())
    uv=mesh.uv_layers.new(name='UVMap');idx=np.empty(len(mesh.loops),'i')
    mesh.loops.foreach_get('vertex_index',idx)
    coords=np.tile(np.array([[0,0],[1,0],[1,1],[0,1]],'f'),(n,1))
    if k in (1,2,3):coords*=np.repeat(buf[:,15:17],4,axis=0)/[8,4]
    if k==11:coords[:,1]=(47-np.repeat(buf[:,17],4)+coords[:,1])/48
    if k==12:coords[:,1]=1-coords[:,1]
    uv.data.foreach_set('uv',coords[idx].ravel())
    # Transfer the editable Blender meshes to the native film renderer.
    xyz=np.empty(v.shape,'f');mesh.vertices.foreach_get('co',xyz.ravel());xyz[:,1]*=-1
    raw=buf.copy();raw[:,:12]=xyz.reshape(-1,12);data[key]=raw
np.savez('stage.npz',**data)
cd=bpy.data.cameras.new('24 mm • FPV');cd.clip_start=.069;cd.clip_end=5000
cam=bpy.data.objects.new('CDUT | 41.23s',cd);camset.objects.link(cam);sc.camera=cam;cam.rotation_mode='QUATERNION'
q0=None
for i,p in enumerate(np.load('flight.npy')):
    xyz,f,r,u=(Vector((x,-y,z)) for x,y,z in p[:-1].reshape(-1,3))
    q=Matrix((r,u,-f)).transposed().to_quaternion()
    if q0 and q0.dot(q)<0:q.negate()
    q0=q.copy();cam.location=xyz;cam.rotation_quaternion=q
    cd.lens=18/math.tan(math.radians(p[-1])*.5)
    for o,field in [(cam,'location'),(cam,'rotation_quaternion'),(cd,'lens')]:o.keyframe_insert(data_path=field,frame=i+1)
for sec,name in [(0,'全校'),(2.2,'西门'),(5,'成功大道'),(7.43,'群雕 · 70周年花坛'),(8.65,'岔路绕行'),(9.58,'水图西侧'),(12.35,'水上图书馆 · 退台'),(13.3,'砚湖 · 柳岸'),(17.47,'西六教'),(18.92,'东风渠'),(22.3,'珙桐花园餐厅'),(25.3,'伞座与咖啡店'),(29.55,'东区教学组团'),(32.23,'东区图书馆'),(34.9,'香樟操场'),(36.53,'CDUT 1956 看台'),(39.9,'成都校区')]:
    sc.timeline_markers.new(name,frame=round(sec*30)+1)
sc.frame_set(400)
for area in bpy.context.screen.areas:
    if area.type=='VIEW_3D':
        area.spaces.active.region_3d.view_perspective='CAMERA'
        area.spaces.active.overlay.show_overlays=False
        area.spaces.active.shading.color_type='VERTEX'
bpy.ops.file.pack_all()
for image in bpy.data.images:
    if image.source=="FILE":
        image.filepath="//"+image.name
        for packed in image.packed_files:
            packed.filepath="//"+image.name

bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('base.blend'),compress=True)
