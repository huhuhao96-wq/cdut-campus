from gate import *
def save_mesh():
    out={name+'@'+str(m):np.asarray(arr,'f') for (name,m),arr in groups.items()}
    np.savez('mesh.npz',**out)
    np.save('glow.npy',np.array(halos,'f'))
    lm=np.empty(lux.shape,dtype=np.uint8)
    for j in range(0,len(lux),256):lm[j:j+256]=np.clip(lux[j:j+256]*127.5,0,255)
    Image.fromarray(lm).save('lux.png',compress_level=1)
    print('panels',sum(len(v) for v in out.values()),'lights',len(halos),'shapes',len(out))
    with open('footprints.csv','w',encoding='utf-8-sig',newline='') as f:
        o=csv.writer(f);o.writerow(['图斑编号','分组或参考区域','局部X (米)','局部Y (米，Blender方向)','占地投影估算 (平米)','楼体估高 (米)','建模层数','高度依据，均未实测'])
        for k,name,x,y,a,h,n,r in notes:o.writerow([k,name,x,-y,a,h,n,r])
if __name__=='__main__':save_mesh()
