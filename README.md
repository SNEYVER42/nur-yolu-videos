# Nur Yolu — video deposu

YouTube @nur_yolu_tr için yatay (2560x1440) videolar. Motor: `yatay-karma-video` skill'i (ortak-hafiza).

- `senaryo/` — onaylı bölüm metinleri
- `yatay/<ad>/` — bölüm klasörü: plan.json, ses, gorsel/ (Gemini), sahneler.py, minyatur/story.js
- `yatay/<ad>/plan.json` push edilince GitHub Actions (`yatay-render`) render eder; çıktı `yatay/<ad>/cikti/<ad>.mp4` + `.tr.srt`
- `yatay/motor`, `yatay/fontlar`, `yatay/minyatur` — skill'den kopya; değişiklik önce ortak-hafiza'daki skill'de yapılır
- Ses: `tts/<ad>.json` push edilince `tts` iş akışı (secret `NUR_YOLU_ELEVEN`) ElevenLabs ile sesi üretir → `yatay/<ad>/ses.mp3` + `ses.json` (kelime zamanlı) + `ses_parca/` (ham parçalar; metni değişmeyen parça tekrar üretilmez). Önce kredi tahmini: `python3 tools/tts.py tts/<ad>.json --kuru`.
