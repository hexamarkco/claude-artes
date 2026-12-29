#!/bin/sh
# Junta a narração ao vídeo e abaixa a trilha enquanto a voz fala.
# uso: narrar.sh video.mp4 voz.mp3 saida.mp4 [atraso em segundos]
D=$(python3 -c "print(int(float('${4:-0.2}')*1000))")
ffmpeg -y -loglevel error -i "$1" -i "$2" -filter_complex "[1:a]adelay=${D}:all=1,aresample=48000,loudnorm=I=-15:TP=-2,apad,asplit[v][k];[0:a][k]sidechaincompress=threshold=0.03:ratio=8:attack=30:release=350,volume=0.75[m];[m][v]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.9[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -movflags +faststart "$3"
