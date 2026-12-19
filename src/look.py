import json
from pathlib import Path
import numpy as np
import sys

def viewAt(p):
    x,y,z,a,b,r,fov=p
    a,b,r=np.radians([a,b,r])
    f=np.array([np.cos(a)*np.cos(b),np.sin(a)*np.cos(b),np.sin(b)])
    rt=np.array([-np.sin(a),np.cos(a),0]);u=np.cross(f,rt)
    return np.array([x,y,z]),f,rt*np.cos(r)-u*np.sin(r),rt*np.sin(r)+u*np.cos(r),fov

if __name__=='__main__':
    root = Path(__file__).resolve().parent
    import render
    presets=json.loads((root/'cameras.json').read_text('utf8'))
    shots=presets['standard']
    if render.test=='water':shots[2]=presets['water']
    if render.test=='cafe':shots[8]=presets['cafe']
    for i in map(int,sys.argv[3:]):
        render.pose=lambda t:viewAt(shots[i])
        render.still(3,5).save(('day' if render.day else 'night')+str(i)+'.jpg',quality=97)
