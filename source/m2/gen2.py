import json, re
import kid2, riso
from riso import PAL
from gen_canvas import to_dc, KEYS, TOK, HEAD, TAIL, grain_svg, mattrs, OUT
from scenes import rough, ht
from avatars import arc_text
HATS=kid2.HATS
def bust_svg(c,u,hat,face):
    body=kid2.kid(c,'bust',hat,face)
    for pid in ('htInk','htBlush','hatch','tee','sock'): body=body.replace(f'url(#{pid})',f'url(#{u}-{pid})')
    return (f'<defs>{riso.defs(c,u)}<g id="{u}-fig">{body}</g><mask id="{u}-mk" maskUnits="userSpaceOnUse" x="0" y="-60" width="420" height="720"><use href="#{u}-fig" filter="url(#{u}-wh)" transform="translate(9,8)"/></mask></defs>'
            f'<rect x="0" y="-60" width="420" height="720" fill="url(#{u}-htSh)" mask="url(#{u}-mk)"/><use href="#{u}-fig" filter="url(#{u}-pp)"/><g filter="url(#{u}-rk)"><use href="#{u}-fig"/></g>')
blocks=''
for h,n,e,m,b in HATS:
    key=h or 'none'
    fig=to_dc(bust_svg(TOK,'@@uid@@',h,(e,m,b))).replace('{{uid}}','{{u}}')
    blocks+=f'<sc-if value="{{{{ is_{key} }}}}" hint-placeholder-val="{{{{ {"true" if key=="none" else "false"} }}}}">\n<svg viewBox="0 -60 420 720" style="width: 100%; height: auto; display: block; overflow: visible" role="img" aria-label="数星星吉祥物 小星 {n}">\n{fig}\n</svg>\n</sc-if>\n'
d=PAL['classic']
props={"hat":{"editor":"enum","options":[(h or 'none') for h,*_ in HATS],"default":"none"}}
for k in KEYS: props[k]={"editor":"color","default":d[k]}
props["uid"]={"editor":None,"default":"mb"}; props["$preview"]={"width":420,"height":720}
isv=', '.join(f"is_{h or 'none'}: hat === '{h or 'none'}'" for h,*_ in HATS)
rv=',\n      '.join(f"{k}: p.{k} ?? '{d[k]}'" for k in KEYS)
comp=f'''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>小星 半身像（帽子组件）</title>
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
    const hat = p.hat ?? 'none';
    return {{
      u: p.uid ?? 'mb', {isv},
      {rv}
    }};
  }}
}}
</script>
</body>
</html>
'''
assert 'stroke-width="' not in comp
open(OUT+'MascotBust.dc.html','w').write(comp); print('bust comp',len(comp))
c=PAL['classic']
def bust_import(uid,hat,left,top,scale):
    # figure coords (x,y) -> (left + s*x, top + s*y); component viewBox starts at y=-60
    return f'<div style="position: absolute; left: {left}px; top: {top-60*scale:.0f}px; width: {420*scale:.0f}px"><dc-import name="MascotBust" uid="{uid}" hat="{hat}" {mattrs(c)} hint-size="{420*scale:.0f}px,{720*scale:.0f}px"></dc-import></div>'
L=c['logo']
def logo_import(uid,left,top,w,mode='word'):
    h=w*340/1020 if mode=='word' else w*560/500
    return f'<div style="position: absolute; left: {left}px; top: {top}px; width: {w}px"><dc-import name="Logo" uid="{uid}" mode="{mode}" ink="{L["ink"]}" shade="{L["shade"]}" face="{L["face"]}" star="{L["star"]}" red="{L["red"]}" hint-size="{w}px,{h:.0f}px"></dc-import></div>'
def bg(u,inner): return to_dc(f'<svg width="1080" height="1080" style="position: absolute; left: 0; top: 0" aria-hidden="true"><defs>{rough(u+"r")}{ht(u+"h2",c["flood2"],2.2,7,75)}</defs>{inner}</svg>')
STAR=riso.STAR
boards={}
# A stamp
u='lkA'
boards['AvLockA']=('头像 A · 圆章式',HEAD('头像 A 圆章式')+f'''<div style="width: 1080px; height: 1080px; position: relative; overflow: hidden; background: {c["paper"]}">
{bg(u, f'<g filter="url(#{u}r)"><circle cx="540" cy="540" r="500" fill="{c["ink"]}"/></g><circle cx="540" cy="540" r="404" fill="{c["flood"]}" stroke="{c["paper"]}" stroke-width="8"/>'+arc_text('让每个孩子 都找到进入文字的方式',540,540,452,-168,-12,42,c['paper']).replace("Noto Sans CJK SC","Noto Sans SC")+''.join(f'<path d="{STAR}" transform="translate({x},{y}) scale(0.13)" fill="{c["flood"]}"/>' for x,y in ((110,620),(970,620))))}
<div style="position: absolute; left: 140px; top: 140px; width: 800px; height: 800px; border-radius: 50%; overflow: hidden">
<div style="position: absolute; left: 160px; top: {130-140-72}px; width: 504px"><dc-import name="MascotBust" uid="lkAm" hat="none" {mattrs(c)} hint-size="504px,864px"></dc-import></div>
</div>
{bg(u+'rb', f'<path d="M140,672 H940 L974,744 L940,816 L974,896 H106 L140,816 L106,744 Z" fill="{c["paper"]}" stroke="{c["ink"]}" stroke-width="6" stroke-linejoin="round"/>')}
{grain_svg(1080,1080,u+'g',0.28)}
{logo_import('lkAl',220,664,640)}
</div>
'''+TAIL(1080,1080))
# B plinth
u='lkB'
boards['AvLockB']=('头像 B · 底座式（推荐）',HEAD('头像 B 底座式')+f'''<div style="width: 1080px; height: 1080px; position: relative; overflow: hidden; background: {c["paper"]}">
{bg(u, f'<g filter="url(#{u}r)"><circle cx="556" cy="476" r="380" fill="url(#{u}h2)"/><circle cx="540" cy="460" r="380" fill="{c["flood"]}"/></g>')}
{bust_import('lkBm','none',290,40,1.25)}
<div style="position: absolute; left: 0; top: 690px; width: 1080px; height: 390px; background: {c["paper"]}"></div>
{grain_svg(1080,1080,u+'g',0.28)}
{logo_import('lkBl',150,640,800)}
</div>
'''+TAIL(1080,1080))
# C stacked
u='lkC'
boards['AvLockC']=('头像 C · 组合字式',HEAD('头像 C 组合字式')+f'''<div style="width: 1080px; height: 1080px; position: relative; overflow: hidden; background: {c["paper"]}">
{bg(u, f'<g filter="url(#{u}r)"><circle cx="560" cy="560" r="420" fill="url(#{u}h2)"/><circle cx="540" cy="540" r="420" fill="{c["flood"]}"/></g>')}
{bust_import('lkCm','none',400,40,1.45)}
{grain_svg(1080,1080,u+'g',0.28)}
{logo_import('lkCl',120,300,440,'stack')}
</div>
'''+TAIL(1080,1080))
# hats sheet
cards=''.join(f'''<div style="display: flex; flex-direction: column; align-items: center; gap: 10px; width: 280px">
<div style="width: 280px"><dc-import name="MascotBust" uid="hs{i}" hat="{h or 'none'}" {mattrs(c)} hint-size="280px,480px"></dc-import></div>
<div style="font-size: 20px; font-weight: 700; color: {c["text"]}">{n}</div>
</div>''' for i,(h,n,*_) in enumerate(HATS))
boards['HatsV3']=('小星 · 帽子合集',HEAD('小星 帽子合集')+f'''<div style="width: 1900px; height: 760px; box-sizing: border-box; padding: 48px 56px; position: relative; overflow: hidden; background: {c["paper"]}; font-family: 'Noto Sans SC', 'PingFang SC', sans-serif; display: flex; flex-direction: column; gap: 20px">
<div style="display: flex; flex-direction: column; gap: 8px; position: relative">
<div style="font-size: 34px; font-weight: 700; color: {c["text"]}">小星 · 帽子合集</div>
<div style="font-size: 17px; color: {c["text"]}">每顶帽子配一种表情；戴帽子时三撮星芒收进帽子里，铅笔改放进胸前口袋</div>
</div>
<div style="display: flex; justify-content: space-between; position: relative; overflow: hidden; height: 560px; align-items: flex-start">{cards}</div>
{grain_svg(1900,760,'hsg',0.22)}
</div>
'''+TAIL(1900,760))
for k,(t,h) in boards.items(): open(OUT+k+'.dc.html','w').write(h)
json.dump({k:t for k,(t,h) in boards.items()},open('boards_titles.json','w'),ensure_ascii=False)
print(list(boards))
