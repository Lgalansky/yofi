import cv2,numpy as np
from PIL import Image
im=cv2.imread('/mnt/user-data/uploads/11d00a47-image.png',cv2.IMREAD_UNCHANGED);print(im.shape);A0=im[:,:,3].astype(np.float32);A0=np.clip((A0-6)/(np.percentile(A0,99)-14),0,1);RGB0=im[:,:,:3].copy();bgr=(im[:,:,:3]*A0[:,:,None]+255*(1-A0[:,:,None])).astype(np.uint8);H,W=bgr.shape[:2]
def flood(seeds,tol,src=bgr):
    M=np.zeros((H+2,W+2),np.uint8)
    for x,y in seeds: cv2.floodFill(src.copy(),M,(x,y),0,(tol,)*3,(tol,)*3,4|cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE|(255<<8))
    return M[1:-1,1:-1]
out=((A0<.5)*255).astype(np.uint8)
S=Image.fromarray(np.dstack([RGB0[:,:,::-1],(A0*255).astype(np.uint8)]),'RGBA');S=S.crop(S.getbbox());S.save('gd/shc.png');print(S.size)
# the dog alone: everything that is not outside, gold rim or blue field
b,g,r=[bgr[:,:,i].astype(int) for i in range(3)]
blue=((b>120)&(b-r>70)&(b-g>25)).astype(np.uint8)
n,L,st,_=cv2.connectedComponentsWithStats(blue,connectivity=4);keep=np.zeros_like(blue)
for i in range(1,n):
    if st[i,4]>400: keep[L==i]=1
gold=((r>190)&(g>105)&(b<140)).astype(np.uint8);n,L,st,_=cv2.connectedComponentsWithStats(gold,connectivity=4);ring=np.zeros_like(gold)
for p in [(620,190),(160,500),(1100,500),(620,1190),(330,930),(900,930)]:
    l=L[p[1],p[0]]
    if l and st[l,2]>300 or l: ring|=(L==l).astype(np.uint8)
print('ring',ring.sum());bg=(out>0)|(keep>0)|(ring>0);dog=(~bg).astype(np.uint8)
dog=cv2.morphologyEx(dog,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(23,23)));n,L,st,_=cv2.connectedComponentsWithStats(dog);l=1+st[1:,4].argmax();dog=(L==l).astype(np.uint8)*255
ff=dog.copy();m=np.zeros((H+2,W+2),np.uint8);cv2.floodFill(ff,m,(0,0),255);dog|=255-ff
dog=cv2.GaussianBlur(cv2.erode(dog,np.ones((3,3),np.uint8)),(0,0),1.2)
D=Image.fromarray(np.dstack([bgr[:,:,::-1],dog]),'RGBA');D=D.crop(D.getbbox());D.save('gd/dogc.png');print(D.size)
C=Image.new('RGB',(1500,620),'#8fc4ff')
for i,x,h in [(S,10,600),(D,620,600)]:
    t=i.resize((int(i.width*h/i.height),h),Image.LANCZOS);C.paste(t,(x,10),t)
for x,h in [(1180,120),(1300,56),(1370,30)]:
    t=S.resize((int(S.width*h/S.height),h),Image.LANCZOS);C.paste(t,(x,20),t)
C.save('gd/cmp.png')
