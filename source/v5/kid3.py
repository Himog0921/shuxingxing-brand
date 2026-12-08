import sys, copy
sys.path.insert(0,'/home/claude/work/m2')
import kid2, kid as K1
from kid2 import Ink, group, hand, mid, STAR, LW, POSES, ttube, tex
from pal import FINAL as F, MASCOT
# ---- extra expressions: patch head() via wrappers on its brow/mouth tables ----
_head=kid2.head
def head(K, eyes='up', mouth='wow', brows='up', hat=None):
    c=K.c; ink=c['ink']
    e2 = 'front' if eyes in ('sleep','wink') else eyes
    m2 = 'grin' if mouth in ('frown','o') else mouth
    b2 = 'up' if brows in ('worry','determined') else brows
    s=_head(K,e2,m2,b2,hat)
    if brows in ('worry','determined'):
        old={'up':"M138,172 Q156,160 176,168 M224,168 Q244,160 262,172"}['up']
        new={'worry':"M140,168 Q158,166 176,156 M224,156 Q242,166 260,168",'determined':"M140,158 Q158,164 178,174 M222,174 Q242,164 260,158"}[brows]
        s=s.replace(f'd="{old}"',f'd="{new}"')
    if mouth in ('frown','o'):
        s=s.replace('d="M182,286 Q200,304 218,286"', 'd="M182,300 Q200,284 218,300"' if mouth=='frown' else 'd="M196,294 Q200,288 204,294 Q206,304 200,306 Q194,304 196,294 Z"')
    if eyes in ('sleep','wink'):
        # cover open eyes with skin and draw closed lids
        targets=(160,240) if eyes=='sleep' else (160,)
        for ex in targets:
            s+=f'<circle cx="{ex}" cy="214" r="28" fill="{c["skin"]}"/>'
            s+=K.line(f"M{ex-20},210 Q{ex},{228 if eyes=='sleep' else 196} {ex+20},210",6)
        if eyes=='sleep':
            s+=f'<circle cx="128" cy="264" r="20" fill="url(#htBlush)"/><circle cx="272" cy="264" r="20" fill="url(#htBlush)"/>'
    return s
kid2_head_orig=kid2.head
POSES['cheer_fist']=copy.deepcopy(POSES['cheer'])
for a in POSES['cheer_fist']['arms']: a['kind']='fist'
POSES['wave']=copy.deepcopy(POSES['ask'])
def outfit(c, name):
    c=dict(c)
    if name=='sports':
        c.update(jacket=F['red'],jacket2=F['paper'],jacket3=F['paper'],tee=F['paper'],tee2=F['blue'],pants=F['blue'],pants2=F['paper'],sock=F['red'],shoe=F['paper'])
    elif name=='raincoat':
        c.update(jacket=F['yellow'],jacket2=F['blue'],jacket3=F['blue'],tee=F['paper'],tee2=F['blue'],pants=F['blue'],pants2=F['yellow'],sock=F['red'],shoe=F['green'])
    elif name=='pajama':
        c.update(jacket='url(#pj)',jacket2=F['yellow'],jacket3=F['yellow'],tee=F['night'],tee2=F['sky'],pants='url(#pj)',pants2=F['night'],sock=F['sky'],shoe=F['sky'])
    elif name=='winter':
        c.update(jacket=F['green'],jacket2=F['yellow'],jacket3=F['red'])
    return c
def scarf(K):
    c=K.c
    o=group([ttube(K,[(160,356),(200,364),(240,356)],34,'url(#scarf)',hatch=False)])
    o+=group([ttube(K,[(222,364),(230,404),(236,434)],26,'url(#scarf)',hatch=False)])
    o+=K.line("M226,438 l-4,10 M234,440 l0,10 M242,436 l4,9",3)
    return o
def extra_svg(K, kind):
    c=K.c; ink=c['ink']
    if kind=='q': return f'<text x="362" y="204" font-family="Noto Sans CJK SC, Noto Sans SC, sans-serif" font-weight="900" font-size="64" fill="{c["red"] if "red" in c else F["red"]}" stroke="{ink}" stroke-width="2.5">?</text>'
    if kind=='wave': return K.line("M372,236 Q388,252 384,276 M388,218 Q410,244 402,282",4.5)
    if kind=='sweat': return f'<path d="M284,150 Q296,170 290,180 Q284,188 276,180 Q272,170 284,150 Z" fill="{F["sky"]}" stroke="{ink}" stroke-width="4" stroke-linejoin="round"/>'
    if kind=='zzz': return f'<text x="292" y="120" font-family="Noto Sans CJK SC, sans-serif" font-weight="900" font-size="46" fill="{F["yellow"]}" stroke="{ink}" stroke-width="3">Z</text><text x="334" y="80" font-family="Noto Sans CJK SC, sans-serif" font-weight="900" font-size="32" fill="{F["yellow"]}" stroke="{ink}" stroke-width="3">z</text>'
    if kind=='rain': return ''.join(K.line(f"M{x},{y} l-6,16",3.5) for x,y in ((60,40),(110,90),(330,30),(360,120),(300,70),(70,170),(380,200),(40,260)))
    if kind=='spark': return ''.join(f'<path d="{STAR}" transform="translate({x},{y}) scale({k}) rotate({r})" fill="{F["yellow"]}" stroke="{ink}" stroke-width="{4/k:.0f}" stroke-linejoin="round"/>' for x,y,k,r in ((62,120,0.12,-10),(350,170,0.1,12),(380,90,0.14,0)))
    if kind=='auto': return None
    return ''
def kid16(c, pose, hat=None, face=None, outfit_name='jacket', buddy_at=None, extra='auto'):
    c=outfit(c,outfit_name); K=Ink(c); P=POSES[pose]; o=[]
    o.append(kid2.pants(K,P['legs']))
    for a in P['arms']:
        if not a['front']: o.append(kid2.sleeve_arm(K,[a['sh'],a['el'],a['wr']]))
        else: o.append(group([ttube(K,[a['sh'],a['el']],28,c['jacket'])]))
    o.append(kid2.jacket(K,P['arms']))
    if outfit_name!='pajama': o.append(kid2.strap_bag(K))
    for a in P['arms']:
        if a['front']: o.append(kid2.sleeve_arm(K,[a['el'],a['wr']]))
    if pose=='read': o.append(K1.book(K))
    o.append(head(K,*(face or P['face']),hat=hat))
    if outfit_name=='winter': o.append(scarf(K))
    for a in P['arms']:
        o.append(hand(K,a['wr'],a['ang'],a['kind'],a['s']))
    b=kid2.buddy(K, 'cheer' if pose.startswith('cheer') and hat is None else pose)
    if buddy_at:
        x,y,r=buddy_at; b=b.replace(b[b.index('translate('):b.index(')',b.index('rotate('))+1],f'translate({x},{y}) rotate({r})',1)
    o.append(b)
    ex=extra_svg(K,extra)
    o.append(K1.extras(K,pose if pose in ('point','ask','think','cheer','read') else '') .replace('<text x="342" y="196"','<text x="362" y="204"') if ex is None else ex)
    return ''.join(o)
STYLES=[
 ('好奇','指星星','point',None,None,'jacket',None,'auto'),
 ('提问','我想知道','ask',None,None,'jacket',None,'q'),
 ('思考','让我想想','think',None,None,'jacket',None,'auto'),
 ('开心','太棒啦','cheer',None,None,'jacket',None,'auto'),
 ('阅读','一行一行读','read',None,None,'jacket',None,''),
 ('你好','打个招呼','wave','cap',('front','big','soft'),'jacket',None,'wave'),
 ('加油','握紧拳头','cheer_fist',None,('front','grin','determined'),'sports',None,''),
 ('有点难','没关系，慢慢来','bust',None,('front','frown','worry'),'jacket',None,'sweat'),
 ('找到啦','亮晶晶','point',None,('up','big','up'),'jacket',(352,226,8),'spark'),
 ('小画家','贝雷帽','think','beret',('side','hmm','think'),'jacket',None,''),
 ('冬天','毛线帽 · 围巾','bust','beanie',('happy','grin','soft'),'winter',None,''),
 ('下雨天','小雨衣','bust',None,('up','smile','up'),'raincoat',None,'rain'),
 ('惊喜','书页折纸帽','cheer','paper',('up','wow','up'),'jacket',(330,330,10),'spark'),
 ('夜读','头灯 · 睡衣','read','lamp',('down','grin','soft'),'pajama',None,''),
 ('晚安','困啦','bust',None,('sleep','o','soft'),'pajama',None,'zzz'),
 ('出发','鸭舌帽 · 运动装','point','cap',('front','grin','determined'),'sports',None,''),
]
