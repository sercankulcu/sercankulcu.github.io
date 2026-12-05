#!/bin/sh
# SadTalker kurulumu: Python 3.10 sanal ortam, CUDA PyTorch, kod ve agirliklar.
# Her sey tools/video/build/sadtalker altina iner (git disi).
set -e
PY310="${PY310:-/c/Users/Sercan/AppData/Local/Programs/Python/Python310/python.exe}"
ROOT="$(cd "$(dirname "$0")" && pwd)/build/sadtalker"
mkdir -p "$ROOT"
cd "$ROOT"

# Antivirus SSL'i araya giriyorsa (AVG wscert.pem) certifi paketine ekleyip pip ve curl'e ver
AV=/c/ProgramData/AVG/Antivirus/wscert.pem
if [ -f "$AV" ]; then
    cat "$(python -c 'import certifi;print(certifi.where())')" "$AV" > ca-bundle.pem
    export PIP_CERT="$ROOT/ca-bundle.pem" CURL_CA_BUNDLE="$ROOT/ca-bundle.pem" SSL_CERT_FILE="$ROOT/ca-bundle.pem"
fi

[ -d venv ] || "$PY310" -m venv venv
PIP="$ROOT/venv/Scripts/python.exe -m pip"
$PIP install -q --upgrade pip wheel "setuptools<70"
$PIP install -q torch==2.0.1 torchvision==0.15.2 torchaudio==2.0.2 --index-url https://download.pytorch.org/whl/cu118

[ -d SadTalker ] || git -c http.sslBackend=schannel clone --depth 1 https://github.com/OpenTalker/SadTalker.git
cd SadTalker
$PIP install -q numpy==1.23.4 face_alignment==1.3.5 imageio==2.19.3 imageio-ffmpeg==0.4.7 librosa==0.9.2 \
    numba resampy==0.3.1 pydub==0.25.1 scipy==1.10.1 kornia==0.6.8 tqdm yacs==0.1.8 pyyaml joblib==1.1.0 \
    scikit-image==0.19.3 basicsr==1.4.2 facexlib==0.3.0 gfpgan av safetensors

get() { [ -s "$2" ] || curl -L --fail -o "$2" "$1"; }
mkdir -p checkpoints gfpgan/weights
R=https://github.com/OpenTalker/SadTalker/releases/download/v0.0.2-rc
get $R/mapping_00109-model.pth.tar checkpoints/mapping_00109-model.pth.tar
get $R/mapping_00229-model.pth.tar checkpoints/mapping_00229-model.pth.tar
get $R/SadTalker_V0.0.2_256.safetensors checkpoints/SadTalker_V0.0.2_256.safetensors
get $R/SadTalker_V0.0.2_512.safetensors checkpoints/SadTalker_V0.0.2_512.safetensors
get https://github.com/xinntao/facexlib/releases/download/v0.1.0/alignment_WFLW_4HG.pth gfpgan/weights/alignment_WFLW_4HG.pth
get https://github.com/xinntao/facexlib/releases/download/v0.1.0/detection_Resnet50_Final.pth gfpgan/weights/detection_Resnet50_Final.pth
get https://github.com/TencentARC/GFPGAN/releases/download/v1.3.0/GFPGANv1.4.pth gfpgan/weights/GFPGANv1.4.pth
get https://github.com/xinntao/facexlib/releases/download/v0.2.2/parsing_parsenet.pth gfpgan/weights/parsing_parsenet.pth
"$ROOT/venv/Scripts/python.exe" -c "import torch;print('torch', torch.__version__, torch.cuda.is_available())"
echo KURULUM_TAMAM
