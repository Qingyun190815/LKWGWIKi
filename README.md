# 洛克王国精灵图鉴 | LKWGWIKi

基于 Web 的洛克王国手游（洛克王国：世界）精灵图鉴，支持筛选、搜索和详情查看。

## 预览

![精灵图鉴预览](screenshot.png)

## 功能

- **精灵图鉴** — 465 只精灵的完整收录，含编号、属性、形态、异色信息
- **多维度筛选** — 按类型（Ⅰ阶 / Ⅱ阶 / 最终形态）、形态（地区 / 首领）、属性（18 种）、异色筛选
- **实时搜索** — 支持按名称或编号搜索
- **详情弹窗** — 点击卡片查看精灵详情及 WIKI 链接
- **响应式布局** — 适配桌面、平板、手机
- **元素主题色** — 每张卡片根据精灵属性自动匹配主题色

## 数据统计

| 项目 | 数量 |
|------|------|
| 精灵总数 | 465 |
| 最终形态 | 225 |
| Ⅰ阶 | 147 |
| Ⅱ阶 | 93 |
| 地区形态 | 89 |
| 首领形态 | 24 |
| 有异色 | 49 |

### 属性分布

| 属性 | 数量 | 属性 | 数量 | 属性 | 数量 |
|------|------|------|------|------|------|
| 草 | 69 | 地 | 76 | 毒 | 44 |
| 水 | 63 | 翼 | 57 | 冰 | 41 |
| 火 | 40 | 普通 | 40 | 萌 | 38 |
| 武 | 33 | 幽 | 33 | 虫 | 35 |
| 电 | 25 | 恶 | 25 | 光 | 27 |
| 幻 | 24 | 机械 | 20 | 龙 | 10 |

## 技术栈

- **前端** — 纯 HTML / CSS / JavaScript（无框架依赖）
- **数据** — Python 脚本从 spirits.json 生成 index.html
- **图片来源** — BiliBili 洛克王国手游 WIKI

## 项目结构

```
LKWGWIKi/
├── index.html          # 生成的精灵图鉴页面
├── generate_html.py    # HTML 生成脚本
├── spirits.json        # 精灵数据源
├── spirits_images/     # 精灵立绘图片（426 张）
├── element_icons/      # 属性图标
├── screenshot.png      # 页面截图
├── CLAUDE.md           # 开发辅助配置
└── README.md
```

## 使用方法

### 在线浏览

直接用浏览器打开 `index.html` 即可。

### 重新生成页面

修改 `spirits.json` 后，运行：

```bash
python generate_html.py
```

### 数据格式

spirits.json 中每条精灵数据结构：

```json
{
  "type": "最终形态",
  "element": "光",
  "form": "原始形态",
  "is_region": false,
  "has_variant": "否",
  "number": 1,
  "name": "迪莫",
  "image_thumb": "https://...",
  "element_icon": "https://...",
  "color": "79,192,255,0.8",
  "wiki_link": "https://wiki.biligame.com/rocom/迪莫",
  "local_image": "spirits_images/001_迪莫.png"
}
```

## 致谢

- 精灵数据及图片来源：[BiliBili 洛克王国手游 WIKI](https://wiki.biligame.com/rocom/)
- 游戏：洛克王国：世界（腾讯魔方工作室）

## License

本项目仅供学习交流使用，精灵形象及相关素材版权归腾讯 / 魔方工作室所有。
