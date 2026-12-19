# Run once in a freshly extracted CDUTScene or CDUTPatrol Unreal project.
from pathlib import Path
import csv
import math
import unreal as ue

V, R = ue.Vector, ue.Rotator
project = Path(ue.Paths.convert_relative_path_to_full(ue.Paths.project_dir())).resolve()
art = project.parent / 'SourceArt'
level_path = '/Game/Yanhu/WestCampus'
assets = ue.EditorAssetLibrary
actors = ue.get_editor_subsystem(ue.EditorActorSubsystem)
levels = ue.get_editor_subsystem(ue.LevelEditorSubsystem)
tools = ue.AssetToolsHelpers.get_asset_tools()
if project.name not in ('CDUTScene','CDUTPatrol') or not (project / (project.name+'.uproject')).is_file():
    raise RuntimeError('Open CDUTScene or CDUTPatrol in its original extracted folder.')
if assets.does_asset_exist(level_path):
    raise RuntimeError('WestCampus already exists. Open it in the Content Browser. It will not be replaced.')

def load_set(filename, group):
    path = art / (filename+'.glb')
    if not path.is_file():
        raise FileNotFoundError(str(path))
    dest = '/Game/Yanhu/Models/' + group
    if not assets.does_directory_exist(dest) or not assets.list_assets(dest, recursive=True):
        task = ue.AssetImportTask()
        for k,val in dict(filename=str(path), destination_path=dest, automated=True, async_=False,
                          replace_existing=False, save=True).items():
            task.set_editor_property(k,val)
        tools.import_asset_tasks([task])
        task.get_objects()
    meshes = []
    for objpath in assets.list_assets(dest, recursive=True):
        obj = assets.load_asset(objpath)
        if isinstance(obj,ue.StaticMesh):
            meshes.append(obj)
    if not meshes:
        raise RuntimeError('No static meshes imported from '+str(path)+'. Check that glTF Interchange is enabled.')
    return meshes

def measure(meshes):
    # The lake and pool occupy one flat mesh. Compare its actual imported
    # bounding box with its source bounds, avoiding a hard-coded up/front convention.
    for item in meshes:
        box = item.get_bounding_box()
        lo,hi = box.min,box.max
        dx,dy = hi.x-lo.x,hi.y-lo.y
        w,h = max(dx,dy),min(dx,dy)
        if w <= 0 or abs(h/w - 164.35/310.73)>.001 or abs((hi.z-lo.z)/w-.18/310.73)>.0002:
            continue
        unit = w/310.73
        cx,cy = (lo.x+hi.x)/2/unit,(lo.y+hi.y)/2/unit
        xx,zz = (cx,cy) if dx>dy else (cy,cx)
        if abs(abs(xx)-69.785)>.5 or abs(abs(zz)-51.005)>.5:
            continue
        east,south = math.copysign(1,xx),-math.copysign(1,zz)
        if dx>dy:
            return (east,0,0,south,unit)
        return (0,east,south,0,unit)
    raise RuntimeError('Lake bounds could not be matched. Import the GLB into a level without combining meshes.')

land = load_set('CDUT-Yanhu','West')
ex,ey,sx,sy,unit = measure(land)
fleet = [load_set('Bike'+str(i),'Bike'+str(i)) for i in range(6)]
if any(len(items)!=1 for items in fleet):
    raise RuntimeError('Each rider must be a single static mesh.')
# Normalize scene so east is +X, south is +Y, one metre is 100 cm.
mirror = ex*sy-ey*sx
correction = -math.degrees(math.atan2(ey*mirror,ex))
scale = 100.0/unit
ue.log('CDUT axis calibration: {} cm/m, yaw {}, mirror {}'.format(unit,correction,mirror))
with (art / 'route.csv').open(encoding='utf-8') as fp:
    route = [(float(a['East_m']),float(a['South_m'])) for a in csv.DictReader(fp)]
if not levels.new_level(level_path):
    raise RuntimeError('Unable to create WestCampus. Save your current changes and try again.')

def mark(a,name,folder):
    a.set_actor_label(name)
    a.set_folder_path('Yanhu/'+folder)
    a.set_editor_property('tags',[ue.Name('CDUT_'+name)])
    return a

def spawn(cls,label,folder,point=V(),rotation=R()):
    return mark(actors.spawn_actor_from_class(cls,point,rotation),label,folder)

def place(item, moving=False, label='', loc=V(), heading=0.0):
    a=spawn(ue.StaticMeshActor, label or item.get_name(), 'Patrol' if moving else 'Campus', loc)
    comp=a.get_component_by_class(ue.StaticMeshComponent)
    comp.set_mobility(ue.ComponentMobility.MOVABLE)
    comp.set_static_mesh(item)
    comp.set_collision_enabled(ue.CollisionEnabled.NO_COLLISION)
    a.set_actor_scale3d(V(scale,mirror*scale,scale))
    a.set_actor_rotation(R(yaw=correction+heading),False)
    a.set_actor_location(loc,False,True)
    if not moving:
        comp.set_mobility(ue.ComponentMobility.STATIC)
    return a

for m in land:
    place(m)
for i,items in enumerate(fleet):
    d=(0,17,61,111,176,239)[i]
    x,y=route[d]
    x1,y1=route[d+1]
    ang=math.degrees(math.atan2(y1-y,x1-x))
    a=place(items[0],True,'Bike'+str(i),V(x*100,y*100,3),90.0+ang)
    if i>1:
        a.set_actor_hidden_in_game(True)
start=spawn(ue.PlayerStart,'Start','Cameras',V(route[0][0]*100,route[0][1]*100,160))
views=[
    ('Lake',(123,-66,1.94),(52,-35,8.55),56),
    ('Library',(-27,4,1.76),(12,-9,6),54),
    ('West6',(300,-151,1.66),(322,-140,7.04),64),
    ('Overview',(133,136,259),(105,-59,0),51)]
for name,xyz,aim,fovy in views:
    p=V(*[v*100 for v in xyz])
    q=V(*[v*100 for v in aim])
    rotation=ue.MathLibrary.find_look_at_rotation(p,q)
    camera=spawn(ue.CameraActor,name,'Cameras',p,rotation)
    cam=camera.get_component_by_class(ue.CameraComponent)
    cam.set_field_of_view(math.degrees(2*math.atan(math.tan(math.radians(fovy*.5))*16/9)))
sun=spawn(ue.DirectionalLight,'Sun','Light',V(0,0,1200),R(pitch=-40,yaw=38))
light=sun.get_component_by_class(ue.DirectionalLightComponent)
light.set_mobility(ue.ComponentMobility.MOVABLE)
light.set_intensity(6.5)
light.set_editor_property('atmosphere_sun_light', True)
spawn(ue.SkyAtmosphere,'Sky','Light')
sky=spawn(ue.SkyLight,'SkyLight','Light',V(0,0,800))
skyc=sky.get_component_by_class(ue.SkyLightComponent)
skyc.set_mobility(ue.ComponentMobility.MOVABLE)
skyc.set_intensity(1.35)
skyc.recapture_sky()
actors.clear_actor_selection_set()
if not levels.save_current_level():
    raise RuntimeError('Save WestCampus manually in the editor.')
ue.get_editor_subsystem(ue.UnrealEditorSubsystem).set_level_viewport_camera_info(p,rotation)
ue.log('CDUT ready. Open /Game/Yanhu/WestCampus. Imported {} campus meshes and six riders.'.format(len(land)))

