"""Makes the four feed photos that replace the ones with children. usage: make.py old_pineroad.png dogcat.png out_dir"""
import sys,cv2,numpy as np
from PIL import Image,ImageFilter
import os
H=os.path.dirname(os.path.abspath(__file__));B=os.path.join(H,'..','..');out=sys.argv[3]
def fit(m,cx=.5,cy=.5,w=480,h=640):
    r=w/h;W0,H0=m.size
    if W0/H0>r: nw=H0*r;x=(W0-nw)*cx;m=m.crop((int(x),0,int(x+nw),H0))
    else: nh=W0/r;y=(H0-nh)*cy;m=m.crop((0,int(y),W0,int(y+nh)))
    return m.resize((w,h),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,90,2))
fit(Image.open(sys.argv[2]).convert('RGB'),.55).save(f'{out}/hugs.jpg',quality=88)
l=Image.open(f'{B}/home-assets/love-hero.webp').convert('RGB');fit(l.crop((545,82,765,374)),.5).save(f'{out}/disco.jpg',quality=88)
fit(Image.open(f'{B}/assets/cards/finn.jpg').convert('RGB'),.5).save(f'{out}/bike.jpg',quality=88)
# Pine road without the two walkers: road copied from the clear road beside them, verge from the verge beside it
im=cv2.imread(sys.argv[1]).astype(np.float32);h,w=im.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
sh=lambda dx,dy:cv2.remap(im,np.clip(xx+dx,0,w-1),np.clip(yy+dy,0,h-1),cv2.INTER_LINEAR)
bl=lambda m,s:cv2.GaussianBlur(m.astype(np.float32),(0,0),s)[:,:,None]
edge=np.interp(yy[:,0],[262,272,286,298,325,336],[252,249,237,222,192,184])[:,None]  # left edge of the road, by row
road=bl(xx>edge,1.6)
rt=np.interp(yy[:,0],[262,275,300,320,336],[276,280,283,290,297])[:,None]-5  # right edge of the road
k=(rt-259)/np.maximum(258-edge,6);rd=cv2.remap(im,np.clip(259+(258-xx)*k,0,w-1).astype(np.float32),yy,cv2.INTER_LINEAR)
fill=rd*road+sh(-36,2)*(1-road)
M=np.zeros((h,w),np.uint8);cv2.rectangle(M,(218,264),(257,334),1,-1)
o=im*(1-bl(M,1.8))+fill*bl(M,1.8)
cv2.imwrite(f'{out}/pineroad.jpg',o.clip(0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,90])
