#!/bin/bash
# One-time setup for a fresh cloud session. Safe to run again.
set -e
ROOT="$(cd "$(dirname "$0")" && pwd)"
export SHORTS_TTS="${SHORTS_TTS:-$HOME/shorts_tts}"
export SHORTS_OUT="${SHORTS_OUT:-$HOME/shorts_out}"
export SHORTS_CACHE="${SHORTS_CACHE:-$HOME/shorts_cache}"
mkdir -p "$SHORTS_TTS" "$SHORTS_OUT" "$SHORTS_CACHE"

echo "== python packages"
pip install -q --break-system-packages moderngl==5.13.0 sherpa-onnx==1.12.30 sherpa-onnx-core==1.12.30 \
    kokoro-onnx==0.6.1 praat-parselmouth opencv-python-headless pillow scipy soundfile numpy 2>&1 | grep -v -i "warning" || true

echo "== Voice 8 (Piper northern_english_male)"
M=vits-piper-en_GB-northern_english_male-medium
if [ ! -f "$SHORTS_TTS/$M/en_GB-northern_english_male-medium.onnx" ]; then
  curl -sSL -o "$SHORTS_TTS/$M.tar.bz2" "https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/$M.tar.bz2"
  tar xjf "$SHORTS_TTS/$M.tar.bz2" -C "$SHORTS_TTS" && rm "$SHORTS_TTS/$M.tar.bz2"
fi

echo "== original voice (Kokoro: am_puck + am_michael)"
export SHORTS_KOKORO="${SHORTS_KOKORO:-$HOME/shorts_kokoro}"; mkdir -p "$SHORTS_KOKORO"
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -f "$SHORTS_KOKORO/$f" ] || curl -sSL -o "$SHORTS_KOKORO/$f" "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f"
done

echo "== fonts"
for f in /usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf /usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf; do
  [ -f "$f" ] || echo "MISSING FONT $f"
done
command -v ffmpeg >/dev/null || echo "MISSING ffmpeg"

echo "== smoke test (voice + one 3D frame)"
cd "$ROOT/engine"
python3 -c "
import voice2 as V
V.set_profile('classic')
a = V.speak('[n] Setup check.') if hasattr(V, 'speak') else None
print('voice ok')
"
python3 make.py v37 --preview 3.0 >/dev/null && ls "$SHORTS_OUT"/prev_v37_* >/dev/null && echo "render ok"
echo
echo "export SHORTS_KOKORO=$SHORTS_KOKORO SHORTS_TTS=$SHORTS_TTS SHORTS_OUT=$SHORTS_OUT SHORTS_CACHE=$SHORTS_CACHE"
