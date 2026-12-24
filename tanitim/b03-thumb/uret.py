# B3 kapakları (Onur Naci/MrBeast kuralı: parlak, en çok 3-4 kelime, başlık sorusuyla uyumlu). Depo kökünde çalıştır.
# Görseller: Release b03 gorsel_x2.zip içinden c028.jpg, c003.jpg → /home/claude/x2 ; c078 depoda.
import sys; sys.path.insert(0, 'tools')
from thumb2 import *
C = 'tanitim/b03-thumb'; X = '/home/claude/x2/'; R = dict(rozet="3. BÖLÜM")
kapak(X + 'c028.jpg', C + '/k1.jpg', (0, 0, 1, 1), [("NEDEN AYRI", 200, BEYAZ), ("BÜYÜDÜ?", 220, SARI)], (1860, 520), 'r', isik=[(700, 560, 160, .5)], karart=(1450, 700, 800, 330, .6), en=1050, **R)
kapak(X + 'c003.jpg', C + '/k2.jpg', (0, 0, 1, 1), [("“MUHAMMED", 190, BEYAZ), ("ÖLDÜRÜLDÜ!”", 190, SARI)], (960, 560), 'm', karart=(960, 780, 1300, 300, .7), en=1700, **R)
kapak('yatay/b03/gorsel/gemini/c078.png', C + '/k3.jpg', (0, 0, 1, 1), [("ONUNLA", 180, BEYAZ), ("BEREKET", 200, SARI), ("GELDİ", 200, SARI)], (60, 300), 'l', karart=(520, 560, 760, 420, .6), en=900, **R)
