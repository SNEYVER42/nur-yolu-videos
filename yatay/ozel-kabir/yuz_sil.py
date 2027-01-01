"""Örtünün dışında kalan ince yanak/sakal kenarını siler, yerine hemen yanındaki zemini koyar. Kullanım: yuz_sil.py GIRIS CIKIS"""
import cv2,numpy as np,sys,shutil
# ad: (y0,y1, örtünün içinde x, dış sınır x)  dış sınır > iç ise sağa bakan kenar
R={'00':[(1062,1146,765,796)],'01':[(736,860,695,732),(736,860,2030,1990)],'02':[(864,1024,795,838),(864,1024,1935,1888)],'03':[]}
I,O=sys.argv[1:]
for n,L in R.items():
    im=cv2.imread(f'{I}/{n}.jpg').astype(np.float32)
    for y0,y1,xi,xo in L:
        s=1 if xo>xi else -1; w=abs(xo-xi); xs=xi+s*np.arange(w+6)
        p=im[y0:y1][:,xs]; hsv=cv2.cvtColor(p.astype(np.uint8),cv2.COLOR_BGR2HSV); k=(hsv[...,2]>205)&(hsv[...,1]<78)
        # her satırda örtünün en dıştaki açık renk pikseli
        ed=np.array([np.flatnonzero(r)[-1]+1 if r.any() else 0 for r in k],float)
        ed=cv2.medianBlur(ed.astype(np.float32).reshape(-1,1),5).ravel(); ed=cv2.GaussianBlur(ed.reshape(-1,1),(1,5),1.2).ravel()
        kay=im[y0:y1][:,np.clip(xs+s*(w-4),0,im.shape[1]-1)]
        j=np.arange(w+6)[None]; a=np.clip(j-(ed[:,None]-1.5),0,2)/2*np.clip((w+5-j)/5,0,1)
        yy=np.arange(y1-y0)[:,None]; a=a*np.clip(np.minimum(yy,y1-y0-1-yy)/3,0,1)
        im[y0:y1][:,xs]=0; t=im[y0:y1]; t[:,xs]=p*(1-a[...,None])+kay*a[...,None]
    cv2.imwrite(f'{O}/{n}.jpg',im.astype(np.uint8),[1,97])
