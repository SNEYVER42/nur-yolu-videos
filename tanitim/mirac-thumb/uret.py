# Miraç özel kapakları. Depo kökünde çalıştır; görseller Release ozel-mirac gorsel_x2.zip → /tmp/x2m
import sys; sys.path.insert(0,'tools')
from thumb2 import *
C='tanitim/mirac-thumb/'; B='/tmp/x2m/m%02d.jpg'; R=dict(rozet="MİRAÇ ÖZEL")
kapak(B%16,C+'m1.jpg',(0,0,1,1),[("ELLİ",250,BEYAZ),("VAKİTTEN",250,BEYAZ),("BEŞE",330,SARI)],(70,170),'l',karart=(420,560,760,620,.55),en=760,**R)
kapak(B%8,C+'m2.jpg',(.04,0,.96,.92),[("MİRAÇ GECESİ",220,BEYAZ),("NE OLDU?",250,SARI)],(960,430),'m',isik=[(960,190,150,.5)],karart=(960,700,1300,330,.6),en=1700,**R)
kapak(B%17,C+'m3.jpg',(0,0,1,1),[("GÖĞÜN",230,BEYAZ),("YEDİ KAPISI",230,SARI)],(1860,470),'r',karart=(1350,720,900,330,.55),en=1180,**R)
