# 数星星 · 品牌视觉库

> 让每个孩子，都找到进入文字的方式。

数星星做的是面向读写有困难的孩子和他们家庭的科普与陪伴。这个仓库收录了品牌的全部视觉资产、设计规范和生成工具。

视觉风格：1950 年代上海装饰风字标 × 孔版（Riso）印刷颗粒 × 绘本感吉祥物「小星」。

## 目录

| 路径 | 内容 |
|---|---|
| `design-system/` | 品牌手册（README）、设计 tokens（颜色 / 字体 / 间距）、组件预览 |
| `assets/01_标志与口号/` | 字标（横排 / 方形 / 单色）、星标、小图标、口号标题字、终版色板（SVG + PNG） |
| `assets/02_小星角色/` | 小星人物设定、16 款造型总表与单人图 |
| `assets/03_社媒/` | 主视觉 KV、头像、主页横幅、公众号封面、小红书封面 / 内页模板、竖版开屏 |
| `assets/04_印刷物料/` | 名片正反面、读行尺书签、星星打卡表（PDF / SVG / PNG） |
| `assets/05_高饱和头像/` | 「找到啦」高饱和社交头像（红底蓝环 / 蓝底红环） |
| `assets/06_矢量轮廓/` | 闭合轮廓的矢量字标，可直接导入 AI / Figma 编辑 |
| `skill/shuxingxing-design-style/` | 设计风格规范（Agent Skill 格式，可给 Claude Code 等 AI agent 直接使用） |
| `tools/` | `lettering.py` 品牌字标生成器、`riso_photo.py` 照片孔版双色处理 |
| `source/` | 生成全部物料的原始 Python 脚本（参考用，内含本地路径，需按需调整） |

## 核心配色

| 名称 | 色值 | 用途 |
|---|---|---|
| 米纸 | `#F4EEE0` | 默认底色 |
| 孔版深蓝 | `#22408C` | 文字、线稿 |
| 中蓝 | `#3459B5` | 色块、网点阴影 |
| 红 | `#EC4A5A` | 只表示「卡点 / 出错」 |
| 黄 | `#FFD43B` | 字标面色、封面 |
| 夜蓝 | `#1F2A55` | 满版说明页、结论条 |

完整规范见 `design-system/README.md` 和 `skill/shuxingxing-design-style/SKILL.md`。

## 工具用法

依赖：Python 3、fontTools、numpy、Pillow、`rsvg-convert`、Noto Sans CJK Black 字体。

```bash
# 生成品牌字标（多行用 | 分隔）
python3 tools/lettering.py '粗心？' 300 out          # -> out.svg / out.png

# 照片孔版双色处理（可选裁切）
python3 tools/riso_photo.py 作业.jpg 作业_riso.png 0 0 1000 300
```

## 使用须知

- 本仓库内容为数星星品牌专有资产，未经授权不得用于其他品牌或商业用途。
- 字体 Noto Sans CJK 遵循 SIL Open Font License。
- 含儿童真实作业的物料（海报、小红书笔记）未收录在本仓库，需在取得家长授权后单独管理。
