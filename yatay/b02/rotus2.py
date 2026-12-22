"""B2 ikinci rötuş: h047 hilal silme; h005/h072/h088/h096 yüz kenarını örtüyle kapatma. Girdi d/z, çıktı d/."""
import cv2,numpy as np
def kar(I,m,dx,dy,b):
    a=cv2.GaussianBlur(m,(0,0),b).astype(np.float32)[...,None]/255
    K=cv2.warpAffine(I,np.float32([[1,0,dx],[0,1,dy]]),(I.shape[1],I.shape[0]),borderMode=cv2.BORDER_REFLECT)
    return np.clip(I*(1-a)+K*a,0,255).astype(np.uint8)
I=cv2.imread('d/z/h047.png');m=np.zeros(I.shape[:2],np.uint8);cv2.circle(m,(982,108),82,255,-1);I=kar(I,m,215,0,14);cv2.imwrite('d/h047.png',I)
r=[I[0:240,860:1100]]
P={'h005':(615,289,45,[(150,140),(200,60),(222,95),(222,165),(204,180),(200,230),(188,300),(150,385),(140,250)],62),
'h072':(1239,658,90,[(200,215),(228,140),(242,150),(236,240),(220,300),(205,330)],50),
'h088':(1437,441,90,[(160,185),(208,90),(224,185),(204,215),(195,262),(162,315),(150,290)],60),
'h096':(1363,498,90,[(180,40),(204,60),(216,85),(216,165),(207,185),(203,240),(186,305),(172,200)],55)}
for k,(x,y,s,p,dx) in P.items():
    J=cv2.imread(f'd/z/{k}.png');f=2*s/390;m=np.zeros(J.shape[:2],np.uint8)
    cv2.fillPoly(m,[np.int32([(x-s+a*f,y-s+b*f) for a,b in p])],255,cv2.LINE_AA)
    J=kar(J,m,dx*f,0,1.0);cv2.imwrite(f'd/{k}.png',J);r.append(J[y-s*2:y+s*2,x-s*2:x+s*2])
cv2.imwrite('d/zz.png',np.hstack([cv2.resize(a,(390,390),interpolation=cv2.INTER_CUBIC) for a in r]))
