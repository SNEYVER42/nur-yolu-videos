"""Eldeki görsellerden yakın plan kareler (m40–m52). Netleştirmeden ÖNCE çalışır."""
import cv2, os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'gorsel')
Y={'m40':('eski-f1',(444,250,1344,756)),'m41':('m15',(700,200,1344,562)),'m43':('m18',(0,300,580,626)),'m44':('m04',(300,120,1000,514)),
 'm45':('eski-f1',(0,300,780,739)),'m46':('m34',(380,240,1000,589)),'m47':('m08',(250,20,1090,492)),'m48':('m16',(330,0,1010,382)),
 'm49':('m17',(560,220,1344,661)),'m50':('m38',(150,380,818,756)),'m51':('m07',(40,180,760,585)),'m52':('m13',(330,120,1060,531))}
for ad,(k,(a,b,c,d)) in Y.items():
    im=cv2.imread(f'{D}/{k}.png' if k.startswith('eski') else f'{D}/gemini/{k}.png'); assert im.shape[1]==1344,k
    cv2.imwrite(f'{D}/gemini/{ad}.png',im[b:d,a:c])
