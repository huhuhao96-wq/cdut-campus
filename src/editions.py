import bpy, math, sys
from mathutils import Matrix,Vector
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from detail_track import angles
sc=bpy.context.scene
assert len(bpy.data.scenes)==1
sc.name='01 · 成都校区夜航'
day=sc.copy()
day.name='02 · 成都校区日景'
day.collection.children.unlink(bpy.data.collections['08   Night illumination'])
day.world=sc.world.copy()
day.world.name='砚湖 · 白昼'
bg=day.world.node_tree.nodes.get('Background')
bg.inputs[0].default_value=(.622,.792,.981,1)
bg.inputs[1].default_value=.97
dl=bpy.data.lights.new('柔光日照','SUN')
dl.energy=2.08
dl.angle=math.radians(4.25)
dl.color=(1,.921,.77)
o=bpy.data.objects.new('日照 · 柳岸',dl)
o.rotation_euler=Vector((.644,.419,1)).to_track_quat('Z','Y').to_euler()
o.location=(72,28,128)
day.collection.objects.link(o)
day.frame_set(400)
detail=day.copy()
detail.name='03 · 水图与珙桐竖屏近景'
cd=bpy.data.cameras.new('3:4 · 近景')
cd.sensor_fit='HORIZONTAL'
cd.clip_start=.052
cd.clip_end=5100
cam=bpy.data.objects.new('水图与珙桐 · 15 秒竖屏',cd)
detail.collection.objects.link(cam)
detail.camera=cam
cam.rotation_mode='QUATERNION'
detail.render.resolution_x=1440
detail.render.resolution_y=1920
detail.frame_end=450
detail.timeline_markers.clear()
for n,name in [(1,'水图 · 柳岸平移'),(181,'珙桐 · 入口花池'),(301,'珙桐 · 红砖庭院')]:
    detail.timeline_markers.new(name,frame=n)
for n in range(450):
    x,y,z,a,b,r,fov=angles((n+.5)/30)
    a,b=math.radians(a),math.radians(b)
    F=Vector((math.cos(a)*math.cos(b),-math.sin(a)*math.cos(b),math.sin(b)))
    R=Vector((-math.sin(a),-math.cos(a),0.))
    cam.rotation_quaternion=Matrix((R,R.cross(F),-F)).transposed().to_quaternion()
    cam.location=x,-y,z
    cd.lens=18/math.tan(math.radians(fov*.5))
    for target,prop in [(cam,'rotation_quaternion'),(cam,'location'),(cd,'lens')]:
        target.keyframe_insert(data_path=prop,frame=n+1)
for owner in (cam,cd):
    for fc in owner.animation_data.action.fcurves:
        for n in (179,299):
            fc.keyframe_points[n].interpolation='CONSTANT'
detail.frame_set(90)
sc.frame_set(400)
day.use_fake_user=True
detail.use_fake_user=True
print([(s.name,s.users) for s in bpy.data.scenes])
guide=bpy.data.texts['01 · 建模说明.txt']
intro="""工程右上角的场景选择器可切换三个版本。01 是夜航，02 是日景，03 是 15 秒竖屏近景。三个场景共用建筑网格。夜航与日景共用漫游相机，近景使用独立相机，分别在第 1、181、301 帧开始三个镜头。日景使用独立的天空和太阳光。窗户与招牌材质在工程中共用，成片的日夜效果由外部着色器分别处理。\n\n"""
guide.from_string(intro+guide.as_string())
bpy.data.texts.new('近景轨迹.txt').write((here/'detail_track.py').read_text('utf8'))
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(here/'build'/'CDUT-Yanhu-Gongtong.blend'),compress=True)
