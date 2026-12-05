#!/bin/sh
# Anlatim metnini birlestir, denetle; hata yoksa uretim kuyruguna ekle.
#   sh tools/video/onayla.sh comp:01_02 comp:07 ...
cd "$(dirname "$0")/../.."
for n in "$@"; do
    out=$(python tools/video/ds_bolum.py "$n" --denetle 2>&1)
    echo "$out" | head -1
    if echo "$out" | grep -q HATA; then
        echo "$out" | grep HATA | head -5
        echo "  -> ONAYLANMADI $n"
        continue
    fi
    python tools/video/anlatim_denetle.py "$n" | grep -E '^\[|son slayt' | grep -v ingilizce | cut -c1-200
    grep -qx "$n" tools/video/build/onay.txt 2>/dev/null || echo "$n" >> tools/video/build/onay.txt
    echo "  -> onay $n"
done
