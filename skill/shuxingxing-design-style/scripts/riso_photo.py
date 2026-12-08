"""数星星 照片孔版双色处理：铅笔→深蓝，红笔批改→红色并错版。用法见文件底部 __main__，或 import riso()。依赖 numpy, Pillow"""
import numpy as np, sys
from PIL import Image, ImageFilter
def hexrgb(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in (0,2,4)],float)
def riso(src,dst,crop=None,paper='#F4EEE0',ink='#22408C',red='#EC4A5A',off=(4,3),seed=1):
    im=Image.open(src).convert('RGB')
    if crop: im=im.crop(crop)
    a=np.asarray(im).astype(float)
    r,g,b=a[...,0],a[...,1],a[...,2]
    L=(0.3*r+0.59*g+0.11*b)/255
    # normalise paper: estimate paper brightness per image (local) -> flatten uneven lighting
    bg=np.asarray(Image.fromarray((L*255).astype('uint8')).filter(ImageFilter.GaussianBlur(40))).astype(float)/255
    rel=np.clip(L/np.maximum(bg,1e-3),0,1.2)
    redm=np.clip(((r-g)-45)/60,0,1)*np.clip(((r-b)-35)/60,0,1)
    dark=np.clip((0.86-rel)/0.45,0,1)*(1-redm)
    rng=np.random.default_rng(seed)
    grain=lambda: np.clip(rng.normal(1,0.22,L.shape),0,1)
    blue_a=np.clip(dark**0.9*grain()*1.05,0,1)
    red_a=np.clip(redm*grain()*1.1,0,1)
    red_a=np.roll(np.roll(red_a,off[1],0),off[0],1)
    P=hexrgb(paper); I=hexrgb(ink); R=hexrgb(red)
    out=np.ones_like(a)*P
    # multiply-like overprint
    out=out*(1-blue_a[...,None])+ (out*I/255)*blue_a[...,None]
    out=out*(1-red_a[...,None]*0.95)+(out*R/255)*red_a[...,None]*0.95
    Image.fromarray(np.clip(out,0,255).astype('uint8')).save(dst)
if __name__=='__main__':
    C='/home/claude/work/lbld/crops/'; O='/home/claude/work/lbld/v2/'
    riso(C+'b3.jpg',O+'r1.png',(0,0,1000,300))
    riso(C+'a2.jpg',O+'r2.png',(0,60,1000,350))
    riso(C+'d3.jpg',O+'r3.png',(0,0,1000,225))
