# İsim + olay kapakları (1. ve 2. bölüm). Depo kökünde çalıştır. Görseller: Release b01 gorsel_x2.zip → /tmp/x2b1, Release b02 gorsel_x2.zip → /tmp/x2
# Yazının altı 935. pikselin üstünde kalır; sağ alttaki YouTube süre kutusu harf kapatmasın.
import sys,os; sys.path.insert(0,'tools')
from thumb2 import *
import glob
C='tanitim/isimli-kapaklar'; os.makedirs(C,exist_ok=True)
A=lambda n:[f for f in glob.glob('/tmp/x2b1/**/g%02d.*'%n,recursive=True)][0]
B='/tmp/x2/h%03d.jpg'; R1=dict(rozet="1. BÖLÜM")
kapak('yatay/b01/gorsel/s10.jpg',C+'/b1-a.jpg',(0,0,1,1),[("FİL VAKASI'NDA",200,BEYAZ),("NE OLDU?",200,SARI)],(1860,90),'r',karart=(1350,270,800,300,.5),en=1010,**R1)
kapak(A(83),C+'/b1-b.jpg',(.03,.12,.91,1),[("FİL KÂBE'YE",165,BEYAZ),("NEDEN YÜRÜMEDİ?",165,SARI)],(960,590),'m',karart=(960,840,1300,300,.75),en=1700,**R1)
kapak(A(77),C+'/b1-c.jpg',(0,.0,1,1),[("KÂBE'Yİ",190,BEYAZ),("YIKMAK",190,SARI),("İSTEDİ",190,SARI)],(60,400),karart=(420,600,700,520,.6),en=730,**R1)
kapak(B%32,C+'/b2-a.jpg',(.08,.16,.92,1),[("PEYGAMBERİMİZİN",190,BEYAZ),("DOĞDUĞU GECE",215,SARI)],(960,550),'m',isik=[(1230,515,110,.75),(1230,480,360,.28)],sutun=(1230,560,95,.6),karart=(960,800,1300,290,.65),en=1780)
kapak(B%5,C+'/b2-b.jpg',(.2,.02,1,.82),[("HZ. ÂMİNE",200,SARI),("NE GÖRDÜ?",190,BEYAZ)],(1860,535),'r',isik=[(1270,440,150,.85),(1270,440,430,.35)],karart=(1450,780,900,330,.65),en=1130)
kapak(B%1,C+'/b2-c.jpg',(.05,.10,.95,1),[("PEYGAMBERİMİZ",175,BEYAZ),("YETİM DOĞDU",205,SARI)],(960,550),'m',isik=[(960,430,120,.7),(960,420,420,.3)],karart=(960,830,1300,300,.7),en=1700)
