import sys; sys.path.insert(0,'/home/claude/work'); sys.path.insert(0,'/home/claude/work/m2')
from contrast import cr
# 终版配色：孔版三原色 + 两种套印色 + 纸 + 夜
FINAL=dict(
 paper='#F4EEE0',   # 米纸（偏暖，减少刺眼）
 cream='#FFF4D2',   # 奶黄阅读底
 ink='#22408C',     # 孔版深蓝：线稿 + 文字
 blue='#3459B5',    # 孔版中蓝：外套、大色块
 red='#EC4A5A',     # 孔版红：头发、强调
 yellow='#FFD43B',  # 孔版黄（暖化，去荧光）
 orange='#F5983B',  # 红+黄套印
 green='#4F9E6E',   # 蓝+黄套印
 night='#1F2A55',   # 夜读蓝
 sky='#D9E4F6',     # 浅蓝网屏（蓝 25%）
)
F=FINAL
MASCOT=dict(paper=F['paper'],ink=F['ink'],skin='#FFCDBE',hair=F['red'],hair2='#B5334A',shirt=F['yellow'],chest=F['red'],eye='#FFFFFF',blush=F['red'],mouth='#7A1F3A',tongue='#FF7B8A',book=F['blue'],shade=F['blue'],
 jacket=F['blue'],jacket2=F['yellow'],jacket3=F['red'],tee=F['paper'],tee2=F['red'],pants=F['orange'],pants2=F['yellow'],sock=F['blue'],shoe=F['red'],strap=F['ink'],bag=F['yellow'],pencil=F['yellow'],nose='#FF8F8F',clip=F['yellow'],buddy=F['yellow'],
 flood=F['yellow'],flood2=F['blue'],text=F['ink'],logo=dict(ink=F['ink'],shade=F['blue'],face=F['paper'],star=F['yellow'],red=F['red']),name='终版')
if __name__=='__main__':
    for a,b in [('ink','paper'),('ink','cream'),('ink','yellow'),('ink','sky'),('paper','blue'),('paper','night'),('yellow','night'),('ink','orange'),('paper','red'),('red','paper'),('blue','paper')]:
        print(f'{a} on {b}: {cr(F[a],F[b]):.2f}')
