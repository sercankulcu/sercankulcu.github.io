"""Bir resmi cizer; ayni anda tek cizim calissin diye sira bekler.  python ciz.py elephants"""
import msvcrt
import os
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")
while True:
    for i in range(1):
        f = open(os.path.join(tempfile.gettempdir(), f"dali-{i}.lock"), "a+")
        try:
            f.seek(0)
            msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
        except OSError:
            f.close()
            continue
        r = subprocess.run([sys.executable, sys.argv[1] + ".py"], cwd=HERE, env=env, creationflags=0x08000000 | 0x00004000, capture_output=True, text=True)
        print((r.stdout + r.stderr)[-3000:])
        sys.exit(r.returncode)
    time.sleep(2)
