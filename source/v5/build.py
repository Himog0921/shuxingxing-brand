import os, sys
from mat import *
O='out/'
for d in ('01_标志与口号','03_社媒','04_印刷物料','02_小星角色'): os.makedirs(O+d,exist_ok=True)
SL=['让每个孩子，','都找到进入文字的方式。']
def kv():
    W,H=1920,1080
    b=flood(1420,600,430)
    b+=stars_count([(1180,170,62),(1040,96,50),(900,180,44)])
    b+=put('开心',1110,150,960)
    b+=word(110,130,860)
    b+=slogan(250,470,64,SL)
    b+=chips(250,720,26)
    b+=T(110,1010,'数星星 · ADHD、阅读障碍与读写障碍的家庭科普',22,400)
    return doc(W,H,b)
def avatar():
    b=flood(540,460,380)
    b+=put('好奇',290-0,-35,1.25*740) if False else put(('你好','','wave',None,('front','big','soft'),'jacket',None,'wave'),250,-20,1000)
    b+=f'<rect x="0" y="700" width="1080" height="380" fill="{F["paper"]}"/>'
    b+=word(150,650,800)
    return doc(1080,1080,b)
def icon():
    import re
    s=open('/home/claude/work/export/shuxingxing_mini_solid.svg').read()
    X=re.search(r'<path d="([^"]+)" fill="#1F2A55"',s).group(1)
    STAR="M0,-100 L24.7,-34 L95.1,-30.9 L40,13 L58.8,80.9 L0,42 L-58.8,80.9 L-40,13 L-95.1,-30.9 L-24.7,-34Z"
    b=flood(540,540,404,F['yellow'],F['red'],0,0,(-4,3.4))
    b+=f'<g transform="translate(227,241) scale(2.9) translate(6,6)"><path d="{X}" fill="{F["red"]}" fill-rule="evenodd" transform="translate(5,5)"/><path d="{X}" fill="{F["ink"]}" fill-rule="evenodd"/><path d="{STAR}" transform="translate(102,44) scale(0.2)" fill="{F["red"]}"/></g>'
    return doc(1080,1080,b,F['blue'],0.2)
def banner():
    W,H=1500,500
    b=flood(1290,360,250)
    b+=stars_count([(1084,140,52),(986,74,44),(892,150,40)])
    b+=put('好奇',1130,20,470,flip=True)
    b+=word(80,40,560)
    b+=slogan(232,262,36)
    b+=chips(236,352,18)
    return doc(W,H,b)
def wechat():
    W,H=900,383
    b=flood(760,250,190)
    b+=put('提问',672,10,370)
    b+=word(40,46,470)
    b+=slogan(160,222,24)
    b+=chips(162,290,14)
    return doc(W,H,b)
def xhs_cover():
    W,H=1242,1660
    b=rect_flood(0,1060,W,600,F['blue'])
    b+=flood(930,1060,330)
    b+=word(70,70,520)
    b+=T(80,470,'[ 这里写标题 ]',96,900)
    b+=T(80,580,'[ 副标题：一句话说清这篇讲什么 ]',40,400)
    b+=chips(84,660,28,('ADHD','家庭教育'))
    b+=put('思考',700,640,980)
    b+=slogan(70,1400,40,SL)
    b+=T(80,1610,'No. [01]',28,700,F['paper'])
    return doc(W,H,b)
def xhs_inner():
    W,H=1242,1660
    b=f'<rect x="40" y="40" width="{W-80}" height="{H-80}" rx="36" fill="{F["cream"]}" stroke="{F["ink"]}" stroke-width="4"/>'
    b+=stack(1040,74,120)
    b+=T(100,150,'[ 01 / 05 ]',30,700)
    b+=T(100,270,'[ 这一页讲一个知识点 ]',64,900)
    y=380
    for line in ('正文 20–24 字一行，行距 1.8 倍，','左对齐，不用两端对齐。','每段不超过 4 行，','重点用加粗，不用斜体和下划线。'):
        b+=T(100,y,line,40,400); y+=72
    y+=40
    b+=T(100,y,'在家可以这样做：',44,900); y+=40
    for i,step in enumerate(('[ 第一步：写清楚要做什么 ]','[ 第二步：一次只做一件事 ]','[ 第三步：做完画一颗星 ]')):
        cy=y+70+i*120
        b+=f'<path d="M0,-100 L24.7,-34 L95.1,-30.9 L40,13 L58.8,80.9 L0,42 L-58.8,80.9 L-40,13 L-95.1,-30.9 L-24.7,-34Z" transform="translate(130,{cy}) scale(0.36)" fill="{F["yellow"]}" stroke="{F["ink"]}" stroke-width="11" stroke-linejoin="round"/>'
        b+=T(130,cy+10,str(i+1),30,900,F['ink'],'middle')
        b+=T(190,cy+14,step,40,700)
    b+=put('阅读',860,1080,520)
    b+=T(100,1560,'数星星 · 让每个孩子，都找到进入文字的方式',26,400)
    return doc(W,H,b,F['paper'],0.12)
def story():
    W,H=1080,1920
    b=flood(540,1180,470)
    b+=word(110,120,860)
    b+=slogan(140,470,62,SL,'center')
    b+=chips(150,720,26)
    b+=stars_count([(780,860,56),(900,790,46),(960,900,40)])
    b+=put('开心',230,820,1100)
    return doc(W,H,b)
def card_front():
    W,H=1063,638
    b=word(170,150,720)
    b+=slogan(250,420,30)
    return doc(W,H,b)
def card_back():
    W,H=1063,638
    b=flood(820,560,300,drop=(-4,3.4))
    b+=put('你好',640,90,600)
    b+=T(80,200,'[ 姓名 ]',56,900,F['paper'])
    b+=T(80,262,'[ 职位 / 身份 ]',30,400,F['paper'])
    b+=T(80,420,'[ 公众号 / 小红书：数星星 ]',28,400,F['paper'])
    b+=T(80,470,'[ 邮箱 ]',28,400,F['paper'])
    return doc(W,H,b,F['blue'],0.2)
def bookmark():
    W,H=709,2126
    b=word(60,100,590)
    b+=f'<rect x="60" y="560" width="589" height="120" rx="16" fill="{F["paper"]}" stroke="{F["red"]}" stroke-width="5" stroke-dasharray="18 10"/>'
    b+=T(354,632,'↑ 镂空窗口：对准正在读的那一行',26,700,F['red'],'middle')
    b+=T(354,760,'读行尺',72,900,F['paper'],'middle')
    b+=T(354,830,'一次只看一行，读得更稳',32,400,F['paper'],'middle')
    b+=flood(354,1600,330,drop=(-4,3.4))
    b+=put('阅读',150,1150,900)
    b+=T(354,2060,'数星星',30,700,F['paper'],'middle')
    return doc(W,H,b,F['blue'],0.2)
def chart():
    W,H=2480,3508
    b=word(160,160,1000)
    b+=slogan(160,500,170,['小星打卡表'])
    b+=T(170,880,'每完成一件小事，就画一颗星。',64,400)
    b+=put('加油',1640,140,1000)
    days=['一','二','三','四','五','六','日']
    x0,y0,cw,rh=160,1180,250,300
    tw=500
    b+=f'<rect x="{x0}" y="{y0}" width="{tw+cw*7}" height="{rh*6}" rx="40" fill="{F["cream"]}" stroke="{F["ink"]}" stroke-width="6"/>'
    for i,dname in enumerate(days):
        b+=T(x0+tw+cw*i+cw/2,y0+190,'周'+dname,64,900,F['ink'],'middle')
    for r in range(5):
        yy=y0+rh*(r+1)
        b+=f'<line x1="{x0}" y1="{yy}" x2="{x0+tw+cw*7}" y2="{yy}" stroke="{F["ink"]}" stroke-width="3"/>'
        b+=T(x0+50,yy+rh/2+22,f'[ 任务 {r+1} ]',56,700)
        for i in range(7):
            cx=x0+tw+cw*i+cw/2; cy=yy+rh/2
            b+=f'<path d="M0,-100 L24.7,-34 L95.1,-30.9 L40,13 L58.8,80.9 L0,42 L-58.8,80.9 L-40,13 L-95.1,-30.9 L-24.7,-34Z" transform="translate({cx},{cy}) scale(0.8)" fill="none" stroke="{F["ink"]}" stroke-width="5" stroke-dasharray="14 10" stroke-linejoin="round"/>'
    for i in range(8):
        xx=x0+tw+cw*i if i else x0+tw
        b+=f'<line x1="{xx}" y1="{y0}" x2="{xx}" y2="{y0+rh*6}" stroke="{F["ink"]}" stroke-width="3"/>' if i<7 else ''
    b+=f'<rect x="160" y="3100" width="2160" height="220" rx="40" fill="{F["yellow"]}" stroke="{F["ink"]}" stroke-width="6"/>'
    b+=T(240,3232,'攒满 [    ] 颗星，可以 [ 换一个小奖励 ]',64,900)
    return doc(W,H,b,F['paper'],0.15)
def charsheet():
    W,H=1600,1100
    LAB=[('L',170,(731,180),'三撮星芒头发','品牌识别，任何动作都保留'),('L',320,(637,343),'星星发夹','小细节，呼应「数星星」'),('L',590,(623,626),'星星伙伴「小亮」','一直陪着他，坐在肩上或跳到头顶'),('L',740,(677,742),'☉ 徽章','字标里的品牌记号，别在外套上'),('L',880,(737,712),'条纹 T 恤','外套里多一层，画面更有层次'),('R',330,(912,386),'胸前口袋的铅笔','读读写写的孩子，随时准备动笔'),('R',470,(737,478),'圆眼小瞳孔 · 粉鼻头 · 雀斑','表情更有个性，一眼记住'),('R',700,(797,748),'撞色外套','蓝色衣身，黄、红两色领子和袖口'),('R',830,(826,831),'斜挎书包','露出一本书，带着书去探索'),('R',960,(780,966),'卷边裤 · 条纹袜 · 红球鞋','全身三处呼应色，站着也好看')]
    b=T(60,92,'小星 · 人物设定',40,900)+T(60,134,'一个正在找方法的孩子：抬头数星星，书包里装着书，胸前口袋插着铅笔。',18,400)
    b+=f'<svg x="{480-30*1.35:.0f}" y="{140-60*1.35:.0f}" width="{460*1.35:.0f}" height="{740*1.35:.0f}" viewBox="-20 -60 460 740" overflow="visible">{fig16(C,S["好奇"],"cs")}</svg>'
    for side,y,(px,py),t,d in LAB:
        ax=430 if side=='L' else 960
        b+=f'<path d="M{ax},{y+14} L{px},{py}" stroke="#0078BF" fill="none" stroke-width="2" stroke-dasharray="1 6" stroke-linecap="round"/><circle cx="{px}" cy="{py}" r="4" fill="#0078BF"/>'
        if side=='L': b+=T(420,y+20,t,19,900,F['ink'],'end')+T(420,y+44,d,15,400,'#4A5A86','end')
        else: b+=T(970,y+20,t,19,900)+T(970,y+44,d,15,400,'#4A5A86')
    sw=[('孔版蓝 外套',F['blue']),('孔版红 头发',F['red']),('孔版黄 书包',F['yellow']),('套印橙 裤子',F['orange']),('米纸 底',F['paper'])]
    for i,(n,v) in enumerate(sw):
        b+=f'<rect x="1400" y="{170+i*40}" width="26" height="26" fill="{v}" stroke="#C9C1AE"/>'+T(1436,170+i*40+20,n,14,400)
    b+=T(1400,150,'孔版三色 + 套印色',17,900)
    b+=T(1400,400,'质感',17,900)+''.join(T(1400,428+i*24,t,14,400,'#4A5A86') for i,t in enumerate(('蜡笔排线','网点腮红与阴影','错位网点影子','斑点脱墨','手印抖动线条')))
    return doc(W,H,b,F['paper'],0.2)
JOBS=[('03_社媒/01_主视觉KV_1920x1080.png',kv,None,False),('03_社媒/02_头像_1080.png',avatar,None,False),('03_社媒/03_小图标_1080.png',icon,None,False),
      ('03_社媒/04_主页横幅_3000x1000.png',banner,3000,False),('03_社媒/05_公众号封面_1800x766.png',wechat,1800,False),
      ('03_社媒/06_小红书封面模板_1242x1660.png',xhs_cover,None,False),('03_社媒/07_小红书内页模板_1242x1660.png',xhs_inner,None,False),
      ('03_社媒/08_竖版开屏_1080x1920.png',story,None,False),
      ('04_印刷物料/01_名片正面_90x54mm.png',card_front,None,True),('04_印刷物料/02_名片背面_90x54mm.png',card_back,None,True),
      ('04_印刷物料/03_读行尺书签_60x180mm.png',bookmark,None,True),('04_印刷物料/04_星星打卡表_A4.png',chart,None,True),
      ('02_小星角色/小星_人物设定.png',charsheet,3200,False)]
if __name__=='__main__':
    only=sys.argv[1:]
    for path,fn,w,pdf in JOBS:
        if only and not any(o in path for o in only): continue
        render(fn(),O+path,w,pdf); print('ok',path)
