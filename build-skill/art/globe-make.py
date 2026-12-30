import cv2,numpy as np,time
im=cv2.imread('/mnt/user-data/uploads/12b87317-image.png');Y0,Y1=468,1345
im=im[Y0:Y1].copy();H,W=im.shape[:2];M=np.zeros((H,W),np.uint8)
o=lambda p:(int(p[0]),int(p[1]-Y0))
def rect(a,b,c,d,p=5): cv2.rectangle(M,o((a-p,b-p)),o((c+p,d+p)),255,-1)
def circ(x,y,r,p=6): cv2.circle(M,o((x,y)),r+p,255,-1)
def pin(x,y,r,tip): circ(x,y,r);cv2.fillPoly(M,[np.array([o((x-r-3,y+4)),o((x+r+3,y+4)),o((x+5,tip+6)),o((x-5,tip+6))])],255)
def line(P,w): 
    P=[np.array(o(p),float) for p in P];from numpy import linspace
    # smooth
    pts=[]
    for i in range(len(P)-1):
        for t in linspace(0,1,12): pts.append(P[i]*(1-t)+P[i+1]*t)
    pts=np.array(pts);k=9;pad=np.pad(pts,((k//2,k//2),(0,0)),'edge');pts=np.array([pad[i:i+k].mean(0) for i in range(len(pts))])
    cv2.polylines(M,[pts.astype(int)],False,255,w)
pin(528,572,26,606);rect(458,600,600,644);line([(575,597),(610,600),(650,612),(692,642)],20)
pin(710,663,26,700);rect(651,693,774,735);line([(742,736),(756,760),(762,776)],20)
pin(760,797,26,834);rect(706,828,816,870)
pin(555,863,38,912);rect(508,895,602,926);rect(472,912,640,970,8);line([(640,945),(680,972),(705,1010),(714,1046)],20)
pin(714,1069,26,1106);rect(665,1096,764,1138)
pin(102,844,25,880);rect(40,871,166,912);line([(184,757),(150,782),(125,812),(112,828)],20);line([(97,912),(97,960),(108,1015),(140,1065),(192,1108)],20)
pin(225,1101,26,1138);rect(157,1129,304,1172)
pin(267,650,46,712);rect(196,690,332,734);rect(194,720,324,778,7);line([(160,712),(200,714)],22)
line([(300,712),(350,716),(400,742),(450,782),(490,824),(530,888)],40);rect(380,706,480,792,0)
cv2.imwrite('globe/mask.png',M);src=im.astype(np.float32);hole=M>0;out=src.copy();R=8;conf=(~hole).astype(np.float32)
srcok0=(~hole).astype(np.uint8);ok=cv2.erode(srcok0,np.ones((2*R+1,2*R+1),np.uint8),borderValue=0)
# inside the globe only: never copy sky onto the sea
g=np.zeros((H,W),np.uint8);cv2.circle(g,(426,905-Y0),404,1,-1);ok&=g
t=time.time();n=0
while hole.any():
    e=cv2.dilate((~hole).astype(np.uint8),np.ones((3,3),np.uint8))>0;F=np.argwhere(hole&e)
    cb=cv2.boxFilter(conf,-1,(2*R+1,2*R+1));gx=cv2.cvtColor(out.astype(np.uint8),cv2.COLOR_BGR2GRAY);gr=cv2.boxFilter(np.abs(cv2.Laplacian(gx,cv2.CV_32F))*(~hole),-1,(2*R+1,2*R+1))
    pr=cb[F[:,0],F[:,1]]*(1+gr[F[:,0],F[:,1]]/40);y,x=F[pr.argmax()];y=int(np.clip(y,R,H-R-1));x=int(np.clip(x,R,W-R-1))
    P=out[y-R:y+R+1,x-R:x+R+1];h=hole[y-R:y+R+1,x-R:x+R+1];m=np.repeat((~h)[:,:,None],3,2).astype(np.float32)
    S=150;a,b,c,d=max(0,y-S),min(H,y+S),max(0,x-S),min(W,x+S)
    q=cv2.matchTemplate(out[a:b,c:d],(P*m),cv2.TM_SQDIFF,mask=m);o2=ok[a+R:a+R+q.shape[0],c+R:c+R+q.shape[1]]
    yy,xx=np.mgrid[0:q.shape[0],0:q.shape[1]];q=q+((yy+a+R-y)**2+(xx+c+R-x)**2)*m.sum()/3*.012;q[o2==0]=1e18
    j=np.unravel_index(q.argmin(),q.shape);B=out[a+j[0]:a+j[0]+2*R+1,c+j[1]:c+j[1]+2*R+1]
    P[h]=B[h];conf[y-R:y+R+1,x-R:x+R+1][h]=cb[y,x]*.98;hole[y-R:y+R+1,x-R:x+R+1]=False;n+=1
print(n,time.time()-t);out=out.clip(0,255).astype(np.uint8)
s=cv2.GaussianBlur(M,(0,0),3).astype(np.float32)[:,:,None]/255;sm=cv2.bilateralFilter(out,5,18,3);out=(out*(1-s)+sm*s).astype(np.uint8)
cv2.imwrite('globe/clean.png',out)
