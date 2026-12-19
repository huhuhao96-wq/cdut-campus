import bpy,os,math,csv,json
from pathlib import Path
from mathutils import Vector,Matrix
here=Path(__file__).parent.resolve()
sc=bpy.context.scene
sc.render.use_sequencer=False
for area in bpy.context.screen.areas:
    if area.type=='VIEW_3D':
        area.spaces.active.clip_end=5500.
        area.spaces.active.clip_start=.05
        area.spaces.active.region_3d.view_camera_zoom=10
msg=bpy.data.texts.new('01 · 建模说明.txt')
msg.write((here/'guide.txt').read_text(encoding='utf8'))
for k,name in [('footprints.csv','02 · 建筑轮廓与估高.csv'),('stage.vert','stage.vert'),('stage.frag','stage.frag'),('day.frag','day.frag'),('flight.py','轨迹插值源代码.txt')]:
    resource=(here/'build'/k) if k=='footprints.csv' else (here/k)
    t=bpy.data.texts.new(name);t.write(resource.read_text(encoding='utf-8-sig'))
bpy.data.texts.new('03 · OpenStreetMap · ODbL.json').write(json.dumps(json.loads((here/'areas.json').read_text('utf8')),ensure_ascii=False,indent=1))
cs=bpy.data.collections.new('09b   实景核对机位');sc.collection.children.link(cs)
names=['西门 · 70周年实拍视角','东区图书馆 · 馆前路','砚湖 · 水图东立面','群雕与校庆时钟','成都校区 · 鸟瞰','东区图书馆 · 入口','香樟操场 · CDUT 1956','珙桐 · 入口花池','珙桐 · 店面与外摆区','水图 · 退台与连廊']
cameras=json.loads((here/'cameras.json').read_text('utf8'))
names.extend(['实拍 A · 柳岸水图 · 1280×1707','实拍 B · 珙桐花池 · 1170×865','实拍 C · 红砖店铺 · 1170×1662'])
shots=cameras['standard']+[cameras['water'],cameras['standard'][7],cameras['cafe']]
for i,(x,y,z,a,b,r,fov) in enumerate(shots):
    a,b,r=map(math.radians,(a,b,r))
    F=Vector((math.cos(a)*math.cos(b),-math.sin(a)*math.cos(b),math.sin(b)))
    R=Vector((-math.sin(a),-math.cos(a),0.));U=R.cross(F)
    R,U=R*math.cos(r)-U*math.sin(r),R*math.sin(r)+U*math.cos(r)
    cd=bpy.data.cameras.new(names[i]);cd.clip_start=.052;cd.clip_end=5100
    cam=bpy.data.objects.new(names[i],cd);cs.objects.link(cam);cam.rotation_mode='QUATERNION'
    cam.rotation_quaternion=Matrix((R,U,-F)).transposed().to_quaternion()
    cam.location=x,-y,z;cd.lens=18/math.tan(math.radians(fov*.5));cd.display_size=.521
    if i>=10:
        cd.sensor_fit='HORIZONTAL'
        cam['对照图宽高']=[(1280,1707),(1170,865),(1170,1662)][i-10]
for i in (-1,1):
    for j in (-1,1):
        for h in [1.25,7.3]:
            light=bpy.data.lights.new('石墙洗墙灯','POINT');light.color=(1,.812,.661)
            light.energy=106 if h<3 else 54;light.shadow_soft_size=.729
            o=bpy.data.objects.new('双塔立面照明',light);bpy.data.collections['08   Night illumination'].objects.link(o)
            o.location=(-320.69,9.74-i*10.54-j*1.86,h)
with open(here/'build'/'footprints.csv',encoding='utf-8-sig') as fp:
    rows=list(csv.reader(fp))[1:]
for k,name,x,y,area,h,n,r in rows:
    col=bpy.data.collections.get(('%03d'%int(k))+' · '+name)
    if not col:continue
    col['图斑编号']=int(k);col['建模层数']=int(n);col['楼体估高（米）']=float(h);col['估算依据']=r
    for obj in col.objects:
        # shift origins to the common footprint centre for building-level editing
        loc=Vector((float(x),float(y),0.0));obj.data.transform(Matrix.Translation(-loc));obj.location=loc
        obj['楼体估高（米）']=float(h);obj['估算依据']=r
for x,y,z,power,tint,size in [(-135,-17,4,810,(1,.775,.53),1.3),(-135,-10,5,850,(.63,.802,1),1.1),(-130,-13.52,10,875,(1,.92,.85),.97),(-139,-13,3.5,220,(1,.71,.5),1.3)]:
    ls=bpy.data.lights.new('雕塑照明','POINT');ls.energy=power;ls.color=tint;ls.shadow_soft_size=size
    ob=bpy.data.objects.new('群雕照明',ls);bpy.data.collections['08   Night illumination'].objects.link(ob);ob.location=x,-y,z
for t in range(-60,61,12):
    x=1170-44.1*math.cos(.345)-t*math.sin(.345);y=131-44.1*math.sin(.345)+t*math.cos(.345)
    ls=bpy.data.lights.new('看台灯','POINT');ls.energy=830;ls.color=(.857,.945,1);ls.shadow_soft_size=3.24
    ob=bpy.data.objects.new('看台灯',ls);bpy.data.collections['08   Night illumination'].objects.link(ob);ob.location=x,-y,9
assert sum('图斑编号' in col for col in bpy.data.collections)==199
assert sum(col.name.startswith('12a') for col in bpy.data.collections)==8
for col in bpy.data.collections:
    if col.name.startswith(('03a','03b','03c','03d','03e','12a','12b','12c')):
        if col.name.startswith('03'):loc=Vector((-131.86,13.37,0.))
        else:loc=sum((Vector(corner) for obj in col.objects for corner in obj.bound_box),Vector())/(8*len(col.objects))
        for o in col.objects:
            o.data.transform(Matrix.Translation(-loc));o.location=loc
            o['reference']='用户提供的实景照片，外观和尺寸估算'
            if col.name.startswith('12a'):o['座椅拼字']=col.name[-1]
for i,(x,y,z,E,r,c) in enumerate([(687,324,3,397,1.6,(1,.73,.48)),(678,323,3,401,1.6,(1,.77,.58)),(677,333,5,547,1.24,(1,.674,.405)),(675,345,4,520,1.6,(1,.69,.52)),(681,353,4,431,1.21,(1,.73,.5)),(694,332,4.1,577,1.43,(1,.813,.619)),(693,346,4,580,1.6,(1,.79,.541)),(682,337,5,361,2.1,(1,.71,.498)),(91,-14,6,1280,2.75,(1,.827,.603)),(78,-42,7,961,2.75,(.97,.83,.68)),(66,-49,7,940,3.6,(.863,.882,1))]):
    ls=bpy.data.lights.new('院落与临水灯光','POINT');ls.energy=E;ls.color=c;ls.shadow_soft_size=r
    ob=bpy.data.objects.new('景观照明',ls);bpy.data.collections['08   Night illumination'].objects.link(ob);ob.location=x,-y,z
for col in bpy.data.collections:
    if not col.name.startswith(('02c','02d','02e','02f','16a','16b','16c','16d','16e','16f')): continue
    for obj in col.objects:
        loc=sum((Vector(p) for p in obj.bound_box),Vector())/8
        obj.data.transform(Matrix.Translation(-loc));obj.location=loc
        obj['reference']='用户提供的实景照片，尺寸及不可见部分为估算'
sc.frame_set(400)
bpy.ops.file.pack_all()
assert not bpy.data.sounds
print('images',[(x.name,bool(x.packed_file)) for x in bpy.data.images if x.source=='FILE'])
print('footprints',sum(1 for col in bpy.data.collections if '图斑编号' in col))
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath,compress=True)
