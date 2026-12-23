#!/usr/bin/env bash
# Checks a short and extracts 3 frames (start, middle, end) to score it with the rubric
# in docs/methodology.md. Needs ffmpeg and ffprobe. Does not edit the video.
# Usage: scripts/score-frames.sh <output.mp4> [frames folder]
set -euo pipefail
video="$1"; out="${2:-frames}"
mkdir -p "$out"
ffprobe -v error -select_streams v:0 -show_entries stream=width,height -show_entries format=duration -of default=nw=1 "$video"
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$video")
for label in start middle end; do
  case $label in
    start)  t=1 ;;
    middle) t=$(python3 -c "print(round($dur/2,2))") ;;
    end)    t=$(python3 -c "print(max(0, round($dur-1.5,2)))") ;;
  esac
  ffmpeg -v error -y -ss "$t" -i "$video" -frames:v 1 "$out/$label.jpg"
  echo "$out/$label.jpg at ${t}s"
done
