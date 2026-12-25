# B1 yeni kapaklar (25.12.2026, tıklama %1,8 → B3 tarzı parlak, ≤4 kelime). Depo kökünde çalıştır.
import sys; sys.path.insert(0, 'tools')
from thumb2 import *
C = 'tanitim/b01-thumb'; G = 'yatay/b01/gorsel/gemini/'; R = dict(rozet="1. BÖLÜM")
kapak(G + 'g81.png', C + '/y1.jpg', (0, 0, 1, 1), [("FİL", 230, BEYAZ), ("ÇÖKTÜ!", 230, SARI)], (1860, 300), 'r', karart=(1500, 480, 700, 420, .6), en=900, **R)
kapak(G + 'g85.png', C + '/y2.jpg', (0, 0, 1, 1), [("GÖKTEN", 190, BEYAZ), ("KUŞLAR GELDİ", 190, SARI)], (960, 640), 'm', karart=(960, 820, 1300, 300, .7), en=1750, **R)
kapak(G + 'g08.png', C + '/y3.jpg', (0, 0, 1, 1), [("KÂBE'YE", 200, BEYAZ), ("YÜRÜMEDİ", 200, SARI)], (960, 90), 'm', karart=(960, 260, 1100, 300, .65), en=1500, **R)
