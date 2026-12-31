# SPDX-License-Identifier: MIT
"""Grade a small PNG sequence at 24 fps and verify a silent MOV on Linux."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys


def libraries(parser):
    if sys.platform!='linux':
        parser.error('Linux rendering host required')
    try:
        import numpy
        import cv2
    except ImportError as exc:
        parser.error(f'{exc}. Install numpy==2.2.6 and opencv-python-headless==4.11.0.86 from requirements.txt')
    for name in ['ffmpeg','ffprobe']:
        if not shutil.which(name):
            parser.error('missing system executable '+name)
    cv2.setNumThreads(2)
    return numpy,cv2


def look(a, i, np, c):
    b, g, r = map(lambda t: t.astype(np.float32), c.split(a))
    Y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    if i == 4:
        w = np.clip((153 - Y) / 33, 0, 1) * np.clip((Y - 25) / 28, 0, 1) * np.clip((b - r - 4) / 17, 0, 1) * np.clip((72 - b + r) / 20, 0, 1) * np.clip((18 - abs(2 * g - r - b)) / 12, 0, 1)
        r += (Y + 1.0 - r) * w * 0.84
        g += (Y + 1.0 - g) * w * 0.62
        b += (Y + 2.0 - b) * w * 0.85
    elif i == 6:
        w = np.clip((Y - 8) / 20, 0, 1) * np.clip((96 - Y) / 37, 0, 1) * np.clip((g - b + 8) / 10, 0, 1) * np.clip((g - r + 8) / 9, 0, 1)
        r += 3.6 * w
        g += 4.2 * w
        b += 3.35 * w
        excess = np.clip((g - np.maximum(r, b) - 13) / 28, 0, 1) * np.clip((g - 34) / 56, 0, 1)
        g -= (g - Y) * 0.75 * excess + g * 0.1 * excess
        r += (Y - r) * 0.34 * excess
        b += (Y - b) * 0.34 * excess
    elif i in (8, 9, 10):
        chroma = np.maximum(np.abs(g - r), np.maximum(np.abs(b - g), np.abs(b - r)))
        w = np.clip((79 - chroma) / 30, 0, 1) * np.clip((r - b + 2) / 8, 0, 1)
        if i == 8:
            w *= np.clip((Y - 60) / 70, 0, 1) * np.clip((252 - Y) / 38, 0, 1)
            d = Y * 0.081 * w
            r -= d
            g -= d
            b -= d
            lift = np.clip((Y - 4) / 24, 0, 1) * np.clip((123 - Y) / 78, 0, 1)
            r += lift * (7.8 + 0.071 * r)
            g += lift * (7.3 + 0.058 * g)
            b += lift * (6.8 + 0.044 * b)
        if i == 9:
            w *= np.clip((Y - 60) / 65, 0, 1)
            r += (Y - r) * 0.32 * w
            g += (Y - g) * 0.32 * w
            b += (Y - b) * 0.32 * w
        if i == 10:
            w *= np.clip((Y - 25) / 38, 0, 1) * np.clip((173 - Y) / 46, 0, 1)
            r += w * 7.0
            g += w * 7.0
            b += w * 8.0
    return np.clip(c.merge([b, g, r]) + 0.5, 0, 255).astype('uint8')

def ease(t):
    x = min(1.0, max(0.0, t))
    return x * x * (3.0 - 2.0 * x)

def overlay(a, t, j, np, c):
    if j > 84:
        a = c.convertScaleAbs(a, alpha=1.0 - ease((j - 84) / 19.0))
    if j > 69 and j < 105:
        w = t[:, :, 3:4].astype('f') * (ease((j - 69) / 10.0) * (1 - ease((j - 98) / 7.0)) / 255.0)
        a[:] = np.clip(a * (1 - w) + t[:, :, :3] * w + 0.5, 0, 255).astype(np.uint8)
    return a

def window(frame, j, mode, np, c):
    """Scale original display-space masks by the new raster dimensions."""
    H, W = frame.shape[0]/2160, frame.shape[1]/3840
    def canopy(a):
        h = a[round(H * 175):round(H * 1010), round(W * 1690):]
        b, g, r = c.split(h.astype('f'))
        s = np.clip((g - r - 23) / 30, 0, 1) * np.clip((g - b - 6) / 17, 0, 1) * np.clip((g - 63) / 63, 0, 1)
        s = c.GaussianBlur(s, (9, 9), 1.6)
        h[:] = np.clip(h * (1.0 - s[:, :, None] * np.array([0.154, 0.214, 0.102], dtype='f')) + 0.5, 0, 255).astype('uint8')
        return a

    def daylight(a):
        b = a[round(H * 1610):]
        w = np.clip(np.arange(len(b), dtype='f')[:, None, None] / (H * 177.0), 0.0, 1.0)
        target = look(b, 4, np, c)
        b[:] = np.clip(b * (1 - w) + target * w + 0.5, 0, 255).astype('uint8')
        return a

    def hotel(a, j):
        b = a[:round(1120 * H)]
        y, x = np.ogrid[:len(b), :b.shape[1]]
        x = x / W
        y = y / H
        lm = c.cvtColor(b, c.COLOR_BGR2GRAY).astype('f')
        edge = np.interp(j, [0, 34, 71], [107, 204, 406]) * 6
        w = np.clip((x.astype('f') - edge + 155) / 178, 0, 1) * np.clip((1110 - y.astype('f')) / 179, 0, 1)
        w *= np.clip((lm - 9) / 46, 0, 1) * np.clip((174 - lm) / 52, 0, 1)
        w *= np.clip((49.0 - (b.max(axis=2).astype('f') - b.min(axis=2))) / 25.0, 0, 1)
        b[:] = np.clip(b + w[..., None] * np.array([6.0, 7.0, 8.0], dtype='f') + 0.5, 0, 255).astype('uint8')
        return a

    def navy(a):
        b = a[round(H * 710):]
        w = np.clip(np.arange(len(b), dtype='f')[:, None, None] / (H * 290.0), 0, 1)
        target = look(b, 4, np, c)
        b[:] = np.clip(b * (1 - w) + target * w + 0.5, 0, 255).astype('uint8')
        h = a[:round(840 * H), round(2100 * W):]
        c0, c1, c2 = c.split(h.astype('f'))
        s = np.clip((c0 - c1 - 12) / 11, 0, 1) * np.clip((c1 - c2 + 2) / 6, 0, 1) * np.clip((15 - c1 + c2) / 6, 0, 1) * np.clip((139 - c0) / 36, 0, 1) * np.clip((c0 - 45) / 30, 0, 1)
        s = c.GaussianBlur(s, (7, 7), 1.25)
        h[:] = np.clip(h * (1.0 - s[:, :, None] * np.array([0.19, 0.143, 0.404], dtype='f')) + 0.5, 0, 255).astype('uint8')
        return a

    def polish(a, j):
        clip = lambda t: np.clip(t, 0.0, 1.0)
        h, w = a.shape[:2]
        if j < 74:
            roi = a[:int(h * 0.485), :int(w * 0.51)]
            Y = c.cvtColor(roi, c.COLOR_BGR2GRAY).astype('f')
            y, x = np.ogrid[:len(roi), :roi.shape[1]]
            q = clip((0.51 - x.astype('f') / w) / 0.16) * clip((0.485 - y.astype('f') / h) / 0.16)
            q *= clip((74 - j) / 19.0) * clip((118 - Y) / 62.0) * clip((Y + 6) / 23)
            roi[:] = np.clip(roi + q[:, :, None] * np.array([6.4, 7.7, 8.2], dtype='f') + 0.5, 0, 255).astype('uint8')
        roi = a[:int(h * 0.201), int(w * 0.42):]
        y, x = np.ogrid[:len(roi), :roi.shape[1]]
        Y = c.cvtColor(roi, c.COLOR_BGR2GRAY).astype('f')
        q = clip((0.201 - y.astype('f') / h) / 0.098) * clip(x.astype('f') / w / 0.158) * clip((126 - Y) / 55.0) * clip((Y - 22) / 24.0)
        roi[:] = np.clip(roi + q[:, :, None] * 3.85 + 0.5, 0, 255).astype('uint8')
        if j > 65:
            roi = a[int(h * 0.43):int(h * 0.835), :int(w * 0.38)]
            b, g, r = map(lambda x: x.astype('f'), c.split(roi))
            Y = 0.2126 * r + 0.7152 * g + 0.0722 * b
            y, x = np.ogrid[:len(roi), :roi.shape[1]]
            q = clip(y.astype('f') / h / 0.064) * clip((0.38 - x.astype('f') / w) / 0.105) * clip((0.405 - y.astype('f') / h) / 0.05) * clip((j - 65) / 19.0)
            q *= clip((b - r - 5) / 18) * clip((93 - b + r) / 26) * clip((Y - 96) / 42.0) * clip((44 - abs(b + r - 2 * g)) / 26.0)
            roi[:] = np.clip(roi * (1.0 - 0.83 * q[:, :, None]) + (Y[:, :, None] + np.array([4.0, 2.0, 2.0], dtype='f')) * (0.83 * q[:, :, None]) + 0.5, 0, 255).astype('uint8')
        return a

    def lift(i, j, a):
        if i not in (11, 12):
            return a
        h, w = a.shape[:2]
        t = np.arange(256, dtype='f')
        l = np.interp(t, [0, 5, 15, 35, 57, 82, 102, 136, 164, 202, 238, 255], [0, 0, 4, 14, 20, 22, 20, 13, 8, 4, 0, 0]).astype('uint8')
        gain = 1.06 - 0.12 * ease(j / 47.0) if i == 11 else 0.82 - 0.72 * ease((j - 5) / 53.0)
        y = c.cvtColor(a, c.COLOR_BGR2GRAY)
        b, g, r = c.split(a)
        chroma = c.subtract(c.max(c.max(b, g), r), c.min(c.min(b, g), r))
        col = c.LUT(chroma, np.interp(t, [0, 24, 64, 88, 165, 255], [255, 255, 173, 112, 30, 2]).astype('uint8'))
        wt = c.multiply(col, c.LUT(y, l), scale=1 / 255.0)
        Y = np.linspace(0, 1, h)
        k = gain * np.interp(Y, [0, 0.32, 0.55, 0.8, 1], [1.31, 1.29, 0.92, 0.76, 0.59])
        wt = c.multiply(wt, c.repeat(k.astype('f')[:, None], 1, w), dtype=c.CV_8U)
        a = c.add(a, c.merge([wt, wt, wt]))
        if i == 12:
            z = a[int(0.51 * h):, :int(0.69 * w)]
            b, g, r = c.split(z.astype('f'))
            y = 0.0722 * b + 0.7152 * g + 0.2126 * r
            Y, X = np.ogrid[:len(z), :z.shape[1]]
            q = np.clip((b - r - 6) / 23.0, 0, 1) * np.clip((91 - b + r) / 34.0, 0, 1) * np.clip((y - 96) / 39.0, 0, 1) * np.clip((42.0 - abs(b + r - 2 * g)) / 24.0, 0.0, 1.0)
            q *= np.clip(Y.astype('f') / (0.079 * h), 0.0, 1.0) * np.clip((0.69 - X.astype('f') / w) / 0.1, 0.0, 1.0) * 0.82
            z[:] = np.clip(z * (1.0 - q[:, :, None]) + (y[:, :, None] + np.array([4.0, 2.0, 2.0], dtype='f')) * q[:, :, None] + 0.5, 0.0, 255.0).astype('uint8')
        return a

    if mode in ('11','12'):
        return lift(int(mode),j,frame)
    if mode in ('13','hotel'):
        return (polish if mode=='13' else hotel)(frame,j)
    return {'canopy':canopy,'navy':navy,'road':daylight}[mode](frame)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source',type=Path)
    parser.add_argument('movie',type=Path)
    parser.add_argument('--look',type=int,choices=(4,6,8,9,10))
    parser.add_argument('--tail',type=Path,help='same-size 8-bit RGBA PNG, fade from input index 70')
    parser.add_argument('--window',choices=('canopy','road','hotel','navy','11','12','13'))
    args = parser.parse_args()
    np,cv = libraries(parser)
    if args.movie.suffix.lower()!='.mov' or args.movie.exists():
        parser.error('supply a new .mov path')
    inputs = sorted(args.source.glob('*.png'))
    if not inputs:
        parser.error('no PNG input')
    first = cv.imread(str(inputs[0]),cv.IMREAD_COLOR)
    if first is None:
        parser.error('invalid first PNG')
    h,w = first.shape[:2]
    if w%2 or h%2:
        parser.error('even dimensions required')
    if args.window and min(h,w)<32:
        parser.error('windows require at least 32 pixels along each axis')
    if args.tail:
        title = cv.imread(str(args.tail),cv.IMREAD_UNCHANGED)
        if title is None or title.shape!=(h,w,4) or title.dtype!=np.uint8 or len(inputs)<105:
            parser.error('tail requires RGBA8 of matching size and at least 105 frames')
    cmd = ['ffmpeg','-v','error','-nostdin','-n','-f','rawvideo','-pix_fmt','bgr24',
           '-s',f'{w}x{h}','-framerate','24','-i','-','-an','-c:v','libx264',
           '-preset','medium','-threads','2','-pix_fmt','yuv420p','-crf','15',str(args.movie)]
    # A fixed display-space curve lifts the lower midtones without a scene-specific mask.
    x = np.arange(256,dtype=np.float32)/255
    curve = np.rint(255*(x+0.12*x*(1-x))).astype('uint8')
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as process:
        for j,path in enumerate(inputs):
            frame = cv.imread(str(path),cv.IMREAD_COLOR)
            if frame is None or frame.shape!=first.shape:
                raise ValueError('invalid or mismatched frame '+path.name)
            if args.look:
                frame = look(frame,args.look,np,cv)
            elif not args.window:
                frame = cv.LUT(frame,curve)
            if args.window:
                frame = window(frame,j,args.window,np,cv)
            if args.tail:
                frame = overlay(frame,title,j,np,cv)
            process.stdin.write(frame.tobytes())
    if process.returncode:
        raise SystemExit('ffmpeg failed; discard partial output')
    info = subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams',
                                    '-of','json',str(args.movie)])
    video, = json.loads(info)['streams']
    actual = (video['width'], video['height'], video['r_frame_rate'], int(video['nb_read_frames']))
    if actual!=(w,h,'24/1',len(inputs)):
        raise ValueError('stream mismatch')
    subprocess.run(['ffmpeg','-v','error','-nostdin','-xerror','-threads','2','-i',str(args.movie),
                    '-f','null','-'],check=True)
    print('MOV_OK', *actual, 'silent')


if __name__=='__main__':
    main()
