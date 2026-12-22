"""Flow kliplerini (24 kare/sn) 30 kare/sn videoya titremesiz hazırlar. b02 için yazıldı: numaraları ve KLASÖRÜ düzenle, yatay/<ad>/ içinde çalıştır."""
import subprocess,numpy as np,cv2
E=['-an','-c:v','libx264','-preset','medium','-crf','13','-pix_fmt','yuv420p','-x264-params','bframes=0:ipratio=1.0:mbtree=0']
for k in (1,2,9,10):  # 24 kare/sn'lik klibin kareleri birebir 30'da oynar: ara kare uydurulmaz
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'klip/k{k}.mp4','-vf','setpts=N/(30*TB)','-r','30',*E,f'klip-30/k{k}.mp4'],check=True)
for k in (3,4):  # uzun gereken klipler: ara kareli sürümde netlik kareler arası eşitlenir
    o=subprocess.run(['ffmpeg','-v','error','-i',f'klip-30/k{k}.mp4','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    F=np.frombuffer(o,np.uint8).reshape(-1,1080,1920,3); n=lambda f:cv2.Laplacian(cv2.cvtColor(f,6),cv2.CV_32F).var()
    l=np.array([n(f) for f in F]); h=np.convolve(np.pad(l,7,'edge'),np.ones(15)/15,'valid')
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-',*E,f'/tmp/k{k}.mp4'],stdin=subprocess.PIPE)
    for f,t in zip(F,h):
        b=cv2.GaussianBlur(f,(0,0),1.0); lo,hi=-1.,2.
        for _ in range(8):
            a=(lo+hi)/2; g=cv2.addWeighted(f,1+a,b,-a,0)
            if n(g)<t: lo=a
            else: hi=a
        p.stdin.write(g.tobytes())
    p.stdin.close(); p.wait(); subprocess.run(['mv',f'/tmp/k{k}.mp4',f'klip-30/k{k}.mp4'])
