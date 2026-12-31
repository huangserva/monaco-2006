# SPDX-License-Identifier: MIT
"""Run a synthetic 13-frame test without changing any existing files."""
import argparse
import subprocess
import sys
from pathlib import Path
import tempfile

if __name__=='__main__':
    p = argparse.ArgumentParser(description=__doc__)
    if sys.platform!='linux':
        p.error('Linux rendering host required')
    try:
        import cv2
        import numpy as np
    except ImportError as exc:
        p.error(f'{exc}. Install numpy==2.2.6 and opencv-python-headless==4.11.0.86 from requirements.txt')
    cv2.setNumThreads(2)
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        for i in range(13):
            image = np.zeros((540,960,3),np.uint8)
            for k in range(8):
                image[:,120*k:120*(k+1)] = (32*k,255-32*k,i*18)
            if not cv2.imwrite(str(tmp/f'{i:04d}.png'),image):
                p.error('cannot write test frame')
        subprocess.run([sys.executable,'-I','-B',str(Path(__file__).with_name('finish.py')),
                        d,str(tmp/'test.mov')],check=True)
