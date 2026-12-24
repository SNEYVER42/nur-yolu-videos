#!/bin/bash
# ./sessiz.sh <sahne>: kareler → sessiz ../yatay/b03/3d/<sahne>.mp4 (yatay 2560x1440)
set -e; O=${CIKTI:-../yatay/b03/3d}; mkdir -p $O; ffmpeg -y -loglevel error -framerate ${FPS:-30} -i out/$1/%04d.jpg -vf "scale=2560:1440:flags=lanczos:in_range=pc:out_range=tv:out_color_matrix=bt709,noise=c0s=3:c0f=t,format=yuv420p" -c:v libx264 -crf 17 -preset medium -maxrate 20M -bufsize 40M -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart $O/$1.mp4
