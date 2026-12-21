# Nur Yolu — video deposu

YouTube @nur_yolu_tr için yatay (2560x1440) videolar. Motor: `yatay-karma-video` skill'i (ortak-hafiza).

- `senaryo/` — onaylı bölüm metinleri
- `yatay/<ad>/` — bölüm klasörü: plan.json, ses, gorsel/ (Gemini), sahneler.py, minyatur/story.js
- `yatay/<ad>/plan.json` push edilince GitHub Actions (`yatay-render`) render eder; çıktı `yatay/<ad>/cikti/<ad>.mp4` + `.tr.srt`
- `yatay/motor`, `yatay/fontlar`, `yatay/minyatur` — skill'den kopya; değişiklik önce ortak-hafiza'daki skill'de yapılır
