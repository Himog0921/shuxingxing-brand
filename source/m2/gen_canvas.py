import re, json, sys
sys.path.insert(0,'/home/claude/work')
from riso import PAL, figure
from scenes import rough, ht, buddy, STAR
OUT='/home/claude/canvas/project/'
KEYS=['paper','ink','skin','hair','hair2','shirt','jacket','jacket2','jacket3','tee','tee2','pants','pants2','sock','shoe','strap','bag','pencil','nose','clip','buddy','chest','eye','blush','mouth','tongue','book','shade']
TOK={k:f'@@{k}@@' for k in KEYS}
def to_dc(svg):
    def fix(m):
        tag,attrs,close=m.group(1),m.group(2),m.group(3)
        styles=[]
        def mv(a):
            styles.append(f'{a.group(1)}: {a.group(2)}'); return ''
        attrs=re.sub(r'\s([a-z]+(?:-[a-z]+)+)="([^"]*)"',mv,attrs)
        if styles:
            if ' style="' in attrs: attrs=attrs.replace(' style="',' style="'+'; '.join(styles)+'; ',1)
            else: attrs+=' style="'+'; '.join(styles)+'"'
        return f'<{tag}{attrs}></{tag}>' if close else f'<{tag}{attrs}>'
    svg=re.sub(r'<([a-zA-Z]+)((?:\s[^<>]*?)?)(/?)>',fix,svg)
    svg=re.sub(r'@@(\w+)@@',r'{{\1}}',svg)
    return svg
POSES=[('point','指星星'),('ask','举手提问'),('think','托腮思考'),('cheer','开心欢呼'),('read','读书')]
blocks=''
for p,_ in POSES:
    fig=figure(TOK,p,'@@uid@@')
    fig=to_dc(fig).replace('{{uid}}','{{u}}')
    cap=p[0].upper()+p[1:]
    blocks+=f'''<sc-if value="{{{{ is{cap} }}}}" hint-placeholder-val="{{{{ {'true' if p=='point' else 'false'} }}}}">
<svg viewBox="10 0 380 650" style="width: 100%; height: auto; display: block; overflow: visible" role="img" aria-label="数星星吉祥物 小星">
{fig}
</svg>
</sc-if>
'''
d=PAL['classic']
props={"pose":{"editor":"enum","options":[p for p,_ in POSES],"default":"point"}}
for k in KEYS: props[k]={"editor":"color","default":d[k]}
props["uid"]={"editor":None,"default":"ms"}; props["$preview"]={"width":380,"height":650}
rv=',\n      '.join(f"{k}: p.{k} ?? '{d[k]}'" for k in KEYS)
isv=', '.join(f"is{p[0].upper()+p[1:]}: pose === '{p}'" for p,_ in POSES)
comp=f'''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>吉祥物 小星（动作 + 孔版质感组件）</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>body{{margin:0}}</style>
</helmet>
<div style="width: 100%; line-height: 0">
{blocks}</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{json.dumps(props,ensure_ascii=False)}'>
class Component extends DCLogic {{
  renderVals() {{
    const p = this.props;
    const pose = p.pose ?? 'point';
    return {{
      u: p.uid ?? 'ms', {isv},
      {rv}
    }};
  }}
}}
</script>
</body>
</html>
'''
assert 'stroke-width="' not in comp and "'" not in json.dumps(props)
open(OUT+'Mascot3.dc.html','w').write(comp)
print('component bytes',len(comp))
def mattrs(c): return ' '.join(f'{k}="{c[k]}"' for k in KEYS)
HEAD=lambda t: f'<!doctype html>\n<html lang="zh-CN">\n<head>\n<meta charset="utf-8">\n<title>{t}</title>\n<script src="./support.js"></script>\n</head>\n<body>\n<x-dc>\n<helmet>\n<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;700&amp;display=swap" rel="stylesheet">\n<style>body{{margin:0}}</style>\n</helmet>\n'
TAIL=lambda w,h: f'</x-dc>\n<script type="text/x-dc" data-dc-script data-props=\'{{"$preview":{{"width":{w},"height":{h}}}}}\'>\nclass Component extends DCLogic {{\n  renderVals() {{\n    return {{}};\n  }}\n}}\n</script>\n</body>\n</html>\n'
def grain_svg(w,h,u,op):
    return to_dc(f'<svg width="{w}" height="{h}" style="position: absolute; left: 0; top: 0; pointer-events: none; mix-blend-mode: multiply" aria-hidden="true"><filter id="{u}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="3" seed="11" stitchTiles="stitch"/><feColorMatrix type="matrix" values="0 0 0 0 0.2 0 0 0 0 0.17 0 0 0 0 0.12 -2.2 0 0 0 1.25"/></filter><rect width="{w}" height="{h}" filter="url(#{u})" opacity="{op}"/></svg>')
files=[]
for k,c in PAL.items():
    u='v3'+k; L=c['logo']
    # avatar
    bg=to_dc(f'<svg width="1080" height="1080" style="position: absolute; left: 0; top: 0" aria-hidden="true"><defs>{rough(u+"ar")}{ht(u+"ah",c["flood2"],2.2,7,75)}</defs><g filter="url(#{u}ar)"><circle cx="556" cy="572" r="440" fill="url(#{u}ah)"/><circle cx="540" cy="556" r="440" fill="{c["flood"]}"/></g></svg>')
    html=HEAD(f'v3 头像 {c["name"]}')+f'''<div style="width: 1080px; height: 1080px; position: relative; overflow: hidden; background: {c["paper"]}">
{bg}
<div style="position: absolute; left: 84px; top: 92px; width: 912px"><dc-import name="Mascot3" uid="{u}am" pose="point" {mattrs(c)} hint-size="912px,1560px"></dc-import></div>
{grain_svg(1080,1080,u+'ag',0.3)}
</div>
'''+TAIL(1080,1080)
    open(OUT+f'AvV3{k.capitalize()}.dc.html','w').write(html); files.append(f'AvV3{k.capitalize()}.dc.html')
    # banner
    bud=buddy(1084,140,52,c,1)+buddy(986,74,44,c,2)+buddy(892,150,40,c,3)
    bg=to_dc(f'<svg width="1500" height="500" style="position: absolute; left: 0; top: 0" aria-hidden="true"><defs>{rough(u+"br",14,5)}{ht(u+"bh",c["flood2"],2.2,7,75)}</defs><g filter="url(#{u}br)"><circle cx="1302" cy="372" r="250" fill="url(#{u}bh)"/><circle cx="1280" cy="350" r="250" fill="{c["flood"]}"/><circle cx="96" cy="470" r="120" fill="url(#{u}bh)"/></g><path d="M1172,196 Q1130,160 1084,140 Q1040,70 986,74 Q930,90 892,150" fill="none" stroke="{c["ink"]}" stroke-width="3" stroke-dasharray="2 10" stroke-linecap="round"/>{bud}</svg>').replace("font-family: Noto Sans CJK SC","font-family: 'Noto Sans SC', 'PingFang SC', sans-serif")
    chips=''.join(f'<span style="background: {c["paper"]}; color: {c["text"]}; border: 2px solid {c["text"]}; border-radius: 999px; padding: 5px 15px; font-size: 18px; font-weight: 700; line-height: 1.4">{t}</span>' for t in ('ADHD','阅读障碍','读写障碍','家庭教育科普'))
    html=HEAD(f'v3 横幅 {c["name"]}')+f'''<div style="width: 1500px; height: 500px; position: relative; overflow: hidden; background: {c["paper"]}; font-family: 'Noto Sans SC', 'PingFang SC', sans-serif">
{bg}
<div style="position: absolute; left: 1148px; top: 24px; width: 274px; transform: scaleX(-1)"><dc-import name="Mascot3" uid="{u}bm" pose="point" {mattrs(c)} hint-size="274px,468px"></dc-import></div>
{grain_svg(1500,500,u+'bg',0.3)}
<div style="position: absolute; left: 84px; top: 56px; width: 600px"><dc-import name="Logo" uid="{u}bl" ink="{L["ink"]}" shade="{L["shade"]}" face="{L["face"]}" star="{L["star"]}" red="{L["red"]}" hint-size="600px,200px"></dc-import></div>
<div style="position: absolute; left: 246px; top: 290px; font-size: 34px; font-weight: 700; line-height: 1.4; letter-spacing: 0.04em; color: {c["text"]}">让每个孩子，都找到进入文字的方式。</div>
<div style="position: absolute; left: 246px; top: 358px; display: flex; gap: 10px">{chips}</div>
</div>
'''+TAIL(1500,500)
    open(OUT+f'BnV3{k.capitalize()}.dc.html','w').write(html); files.append(f'BnV3{k.capitalize()}.dc.html')
# pose sheet (classic)
c=PAL['classic']
cards=''.join(f'''<div style="display: flex; flex-direction: column; align-items: center; gap: 12px">
<div style="width: 300px"><dc-import name="Mascot3" uid="ps{p}" pose="{p}" {mattrs(c)} hint-size="300px,513px"></dc-import></div>
<div style="font-size: 22px; font-weight: 700; color: {c["text"]}">{n}</div>
</div>''' for p,n in POSES)
html=HEAD('小星 动作合集')+f'''<div style="width: 1900px; height: 820px; box-sizing: border-box; padding: 48px 64px; position: relative; overflow: hidden; background: {c["paper"]}; font-family: 'Noto Sans SC', 'PingFang SC', sans-serif; display: flex; flex-direction: column; gap: 28px">
<div style="display: flex; flex-direction: column; gap: 8px; position: relative">
<div style="font-size: 34px; font-weight: 700; color: {c["text"]}">小星 · 五个常用动作</div>
<div style="font-size: 17px; color: {c["text"]}">指星星 · 举手提问 · 托腮思考 · 开心欢呼 · 读书　｜　孔版质感：错位网点影子、斑点脱墨、网点腮红</div>
</div>
<div style="display: flex; justify-content: space-between; position: relative">{cards}</div>
{grain_svg(1900,820,'psg',0.25)}
</div>
'''+TAIL(1900,820)
open(OUT+'PosesV3.dc.html','w').write(html); files.append('PosesV3.dc.html')
print(files)

LAB=[('L',170,(731,180),'三撮星芒头发','品牌识别，任何动作都保留'),
     ('L',320,(637,343),'星星发夹','小细节，呼应「数星星」'),
     ('L',590,(623,626),'星星伙伴「小亮」','一直陪着他，坐在肩上或跳到头顶'),
     ('L',740,(677,742),'☉ 徽章','字标里的品牌记号，别在外套上'),
     ('L',880,(737,712),'条纹 T 恤','外套里多一层，画面更有层次'),
     ('R',340,(896,376),'耳后的铅笔','读读写写的孩子，随时准备动笔'),
     ('R',470,(737,478),'圆眼小瞳孔 · 粉鼻头 · 雀斑','表情更有个性，一眼记住'),
     ('R',700,(797,748),'撞色外套','蓝色衣身，黄、红两色领子和袖口'),
     ('R',830,(826,831),'斜挎书包','露出一本书，带着书去探索'),
     ('R',960,(780,966),'卷边裤 · 条纹袜 · 红球鞋','全身三处呼应色，站着也好看')]
lines=''; labels=''
for side,y,(px,py),t,dsc in LAB:
    ax = 430 if side=='L' else 960
    lines+=f'<path d="M{ax},{y+14} L{px},{py}" stroke="#0078BF" style="fill: none; stroke-width: 2; stroke-dasharray: 1 6; stroke-linecap: round"></path><circle cx="{px}" cy="{py}" r="4" fill="#0078BF"></circle>'
    if side=='L':
        labels+=f'<div style="position: absolute; left: 60px; top: {y}px; width: 360px; text-align: right; display: flex; flex-direction: column; gap: 2px"><div style="font-size: 19px; font-weight: 700">{t}</div><div style="font-size: 15px; line-height: 1.5; color: #4A5A86">{dsc}</div></div>'
    else:
        labels+=f'<div style="position: absolute; left: 970px; top: {y}px; width: 380px; display: flex; flex-direction: column; gap: 2px"><div style="font-size: 19px; font-weight: 700">{t}</div><div style="font-size: 15px; line-height: 1.5; color: #4A5A86">{dsc}</div></div>'
c=PAL['classic']
sw=''.join(f'<div style="display: flex; align-items: center; gap: 8px; font-size: 14px"><span style="width: 26px; height: 26px; background: {v}; box-shadow: inset 0 0 0 1px #C9C1AE"></span>{n}</div>' for n,v in (('中蓝 外套',c['jacket']),('亮红 头发',c['hair']),('亮黄 书包',c['bag']),('橙（红+黄套印）裤子',c['pants']),('米纸 底',c['paper'])))
html=HEAD('小星 人物设定')+f'''<div style="width: 1600px; height: 1100px; position: relative; overflow: hidden; background: {c["paper"]}; font-family: 'Noto Sans SC', 'PingFang SC', sans-serif; color: {c["text"]}">
<div style="position: absolute; left: 60px; top: 44px; display: flex; flex-direction: column; gap: 8px">
<div style="font-size: 38px; font-weight: 700; letter-spacing: 0.04em">小星 · 人物设定</div>
<div style="font-size: 17px; line-height: 1.6; color: #4A5A86">一个正在找方法的孩子：抬头数星星，书包里装着书，耳朵后面夹着铅笔。</div>
</div>
<div style="position: absolute; left: 480px; top: 140px; width: 513px"><dc-import name="Mascot3" uid="cs" pose="point" {mattrs(c)} hint-size="513px,877px"></dc-import></div>
<svg width="1600" height="1100" style="position: absolute; left: 0; top: 0; pointer-events: none" aria-hidden="true">{lines}</svg>
{labels}
<div style="position: absolute; left: 1400px; top: 140px; width: 170px; display: flex; flex-direction: column; gap: 10px">
<div style="font-size: 17px; font-weight: 700">孔版三色 + 套印色</div>
{sw}
<div style="margin-top: 14px; font-size: 17px; font-weight: 700">质感</div>
<div style="font-size: 14px; line-height: 1.7; color: #4A5A86">蜡笔排线<br>网点腮红与阴影<br>错位网点影子<br>斑点脱墨<br>手印抖动线条</div>
</div>
{grain_svg(1600,1100,'csg',0.22)}
</div>
'''+TAIL(1600,1100)
open(OUT+'CharSheet.dc.html','w').write(html)
print('charsheet ok')
