import cv2,numpy as np
rng=np.random.default_rng(3)
def oku(k): return cv2.imread(f'g/{k}.png')
def sil(im,o,z,kut):
    m=np.zeros(im.shape[:2],np.uint8)
    for x0,y0,x1,y1 in kut: m[int(o[1]+y0/z):int(o[1]+y1/z)+1,int(o[0]+x0/z):int(o[0]+x1/z)+1]=255
    return cv2.inpaint(im,m,4,cv2.INPAINT_TELEA)
def yuz(im,o,z,p,ust,tas):
    """p: sol-üst, sağ-üst, sağ-alt, sol-alt (büyütülmüş kırpım koordinatı). Üst %74 düz örtü, alt %26 taş."""
    S=8;p=np.float32(p)/z+np.float32(o);x0,y0=np.floor(p.min(0)).astype(int)-2;x1,y1=np.ceil(p.max(0)).astype(int)+3
    w,h=x1-x0,y1-y0;W,H=400,400
    t=np.zeros((H,W,3),np.float32);t[:]=ust
    kiv=cv2.GaussianBlur(rng.normal(0,1,(1,W)).astype(np.float32),(0,0),12);kiv/=abs(kiv).max()
    t*=(1+.22*kiv[...,None]);c=int(H*.74);t[c:]=tas
    for r in range(4):
        y=c+r*26;t[y:y+3]*=.6
        for x in range((r%2)*24,W,48): t[y:y+26,x:x+4]*=.68
    t[c-4:c]*=.6
    t+=cv2.GaussianBlur(rng.normal(0,14,(H,W,1)).astype(np.float32),(0,0),2)[...,None]
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[W,0],[W,H],[0,H]]),np.float32((p-[x0,y0])*S))
    kat=cv2.warpPerspective(np.clip(t,0,255),M,(w*S,h*S));a=cv2.warpPerspective(np.ones((H,W),np.float32),M,(w*S,h*S))
    kat=cv2.resize(kat,(w,h),interpolation=cv2.INTER_AREA);a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA)[...,None]
    b=im[y0:y1,x0:x1].astype(np.float32);im[y0:y1,x0:x1]=np.clip(b*(1-a)+kat*a if False else b*(1-a)+kat,0,255).astype(np.uint8)
I=oku('h016');o=(851,310);z=370/141
I=sil(I,o,z,[(306,180,370,258),(182,232,234,288)])
yuz(I,o,z,[(61,60),(200,70),(198,259),(60,248)],(30,40,54),(62,80,98));yuz(I,o,z,[(200,70),(311,57),(311,243),(198,259)],(17,22,29),(38,49,60));cv2.imwrite('g/h016.png',I)
I=oku('h019');o=(909,341);z=370/114
I=sil(I,o,z,[(284,190,356,256),(170,255,225,278)])
yuz(I,o,z,[(91,96),(185,109),(185,260),(90,242)],(24,32,44),(50,66,84));yuz(I,o,z,[(185,109),(290,100),(290,242),(185,260)],(16,21,29),(36,47,60));cv2.imwrite('g/h019.png',I)
I=oku('h017');o=(816,351);z=370/83
yuz(I,o,z,[(55,70),(180,80),(180,242),(53,223)],(38,30,27),(66,58,54));yuz(I,o,z,[(180,80),(267,66),(267,223),(180,242)],(26,20,18),(48,42,39));cv2.imwrite('g/h017.png',I)
I=oku('h075');I=sil(I,(1240,268),370/83,[(226,-60,322,172)]);cv2.imwrite('g/h075.png',I)
r=[cv2.resize(oku(k)[y-40:y+130,x-60:x+210],None,fx=2.4,fy=2.4,interpolation=cv2.INTER_CUBIC) for k,x,y in [('h016',851,310),('h019',909,341),('h017',816,351)]]
r.append(cv2.resize(oku('h075')[200:370,1074:1344],None,fx=2.4,fy=2.4))
cv2.imwrite('k/r.png',np.vstack([np.hstack(r[:2]),np.hstack(r[2:])]))
