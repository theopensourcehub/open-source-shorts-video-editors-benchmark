#!/bin/bash
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq >/dev/null
apt-get install -y -qq --no-install-recommends libharfbuzz0b libfreetype6 libpng16-16t64 libegl1 libegl-mesa0 libgl1 libgl1-mesa-dri libglx-mesa0 libgbm1 libfontconfig1 libxkbcommon0 libdbus-1-3 libglib2.0-0 libicu74 libzstd1 libb2-1 libdouble-conversion3 libpcre2-16-0 libmd4c0 libssl3t64 libasound2t64 libpulse0 libxcb1 libwayland-client0 libvulkan1 libx11-6 fonts-dejavu-core ca-certificates curl xvfb xauth libva-drm2 libva2 libva-x11-2 libdrm2 libvdpau1 libxcb-cursor0 libxcb-icccm4 libxcb-image0 libxcb-keysyms1 libxcb-randr0 libxcb-render-util0 libxcb-shape0 libxcb-xkb1 libxkbcommon-x11-0 libxcb-xinerama0 libxcb-sync1 libxcb-xfixes0 libxcb-shm0 libxcb-render0 libx11-xcb1 locales >/dev/null 2>&1
export DRIFT_WORKSPACE=/work XDG_CONFIG_HOME=/data/config XDG_DATA_HOME=/data/share XDG_CACHE_HOME=/data/cache XDG_RUNTIME_DIR=/tmp/run
mkdir -p /tmp/run /data/config /data/share /data/cache
cd /work
echo "starting drift $(date)"
export LANG=C.UTF-8 QT_QPA_PLATFORM=xcb

Xvfb :99 -screen 0 1280x1024x24 +extension GLX >/tmp/xvfb.log 2>&1 &
sleep 4; export DISPLAY=:99
exec /app/root/AppRun --headless --mcp-host 0.0.0.0 --mcp-port 4731 --mcp-token drifttesttoken
