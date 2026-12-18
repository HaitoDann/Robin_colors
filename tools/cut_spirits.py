# Découpe les esprits bleu et rouge de la planche concept et retire le fond bleu nuit.
import numpy as np
from PIL import Image
src = Image.open('art/spirits_concept.webp').convert('RGB')
a = np.asarray(src).astype(float)
bg = np.array([9, 19, 52], float)
def cut(box, name):
    c = a[box[1]:box[3], box[0]:box[2]]
    d = np.abs(c - bg).max(axis=2)
    alpha = np.clip((d - 8) / 90, 0, 1)
    rgb = bg + (c - bg) / np.maximum(alpha, 1e-3)[..., None]
    rgb = np.clip(rgb, 0, 255)
    from scipy import ndimage
    lab, n = ndimage.label(alpha > 0.25)
    sizes = ndimage.sum(np.ones_like(alpha), lab, range(1, n + 1))
    keep = lab == 1 + int(np.argmax(sizes))
    keep = ndimage.binary_dilation(keep, iterations=12)
    alpha = alpha * keep
    out = np.dstack([rgb, alpha * 255]).astype(np.uint8)
    im = Image.fromarray(out, 'RGBA')
    im = im.crop(im.getbbox())
    im.save(f'prototype/{name}.png'); print(name, im.size)
cut((505, 15, 800, 480), 'blue')
cut((515, 500, 810, 895), 'red')
