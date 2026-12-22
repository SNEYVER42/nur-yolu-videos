import sys; sys.path.insert(0,'tools')
from thumb2 import *
G='/tmp/x2/h%03d.jpg'
kapak(G%32,'/tmp/kp/1.jpg',(.08,.16,.92,1),[("MEKKE'DE",185,BEYAZ),("O GECE",240,SARI)],(70,190),isik=[(1230,590,110,.75),(1230,560,360,.28)],sutun=(1230,640,95,.6),karart=(480,360,760,330,.5))
kapak(G%5,'/tmp/kp/2.jpg',(.2,.02,1,.82),[("ANNESİ",190,BEYAZ),("NE GÖRDÜ?",178,SARI)],(1860,540),'r',isik=[(1270,440,150,.85),(1270,440,430,.35)],karart=(1450,760,900,330,.65),rozet_yer=(60,60))
kapak(G%47,'/tmp/kp/3.jpg',(.2,.1,1,.9),[("O EVDE",190,BEYAZ),("NE OLDU?",215,SARI)],(960,620),'m',isik=[(1365,680,90,.8),(1365,620,380,.35)],karart=(960,900,1100,300,.6))
kapak(G%79,'/tmp/kp/4.jpg',(0,0,1,1),[("BU IŞIK",200,BEYAZ),("NEREYE GİTTİ?",168,SARI)],(70,640),isik=[(130,780,60,.5)],karart=(700,880,1000,300,.5))
