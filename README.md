# tcm-toolbox · 中医工具箱

> 🌿 **English visitors**: Take the **free TCM Body Type Quiz** (1 minute, 9 body types) → **[tizhi.cloudworkflowdone.com/en](https://tizhi.cloudworkflowdone.com/en/index.html)** — or browse the [English body type guides](https://tizhi.cloudworkflowdone.com/en/articles/index.html).

**线上地址：https://tizhi.cloudworkflowdone.com**

把「免费在线小工具」做成 ToC 流量入口：工具免费好用 → SEO + 社媒带来持续搜索流量 → 广告 / 联盟佣金 / 导流变现。

## 选题路线图

| # | 工具 | 定位 | 关键词逻辑 | 状态 |
|---|------|------|-----------|------|
| 01 | **中医体质自测** | 流量 + 厚朴/小红书导流双引擎 | 「体质测试」「九种体质」「湿热体质怎么调理」等长尾词，测完的人天然想找调理方法 | ✅ 已完成 |
| 02 | 今日老黄历 / 黄道吉日查询 | 纯流量型，日重复访问 | 「今日黄历」「2027 黄道吉日」搜索量大，日历类页面天然适合挂广告 | 规划中 |
| 03 | 预产期 / 孕期计算器 | 流量 + 母婴联盟佣金 | 「预产期计算器」月搜索量大、人群明确，一次搜索即用 | 规划中 |

**选题原则**：一看就想用 → 点开网页就能用（不用装环境）→ 结果自带分享钩子 → 场景化长尾词可排名。

## 目录结构

```
tcm-toolbox/
├── README.md
├── LICENSE (MIT)
├── sitemap.xml            # 由 build.py 生成（上线后改 SITE_URL 重新生成）
├── 01-tizhi-check/
│   └── index.html         # 单文件工具，零依赖，可直接静态托管
└── articles/              # 长尾词 SEO 文章（知识库）
    ├── style.css          # 文章页共用样式
    ├── build.py           # 内容 + 模板 → 一键生成所有页面
    ├── index.html         # 文章列表页
    └── *.html             # 10 篇文章（由 build.py 生成）
```

工具是**单文件 HTML**；文章走「内容写进 build.py → 一键生成」的模式，改内容只改 build.py，跑一下全量重出。

## 01 · 中医体质自测

- **内容**：36 道题，9 种体质（平和 + 8 种偏颇），评分换算按《中医体质分类与判定》标准（转化分 = (原始分-条目数)/(条目数×4)×100）
- **判定规则**：偏颇体质 ≥40 判定符合、30–39 倾向；平和质 ≥60 且其余均 <30 判定平和
- **体验**：单题单屏自动跳转 + 进度条 + 大白话调理建议 + 各维度分数条 + 一键复制分享文案
- **视觉**：宣纸底、朱砂点缀、衬线字体，移动端优先

## 文章库（10 篇，长尾词全覆盖）

| 文章 | 目标关键词 |
|------|-----------|
| 湿热体质怎么调理 | 湿热体质、口苦、长痘 |
| 痰湿体质怎么减肥 | 痰湿体质、湿气重、虚胖 |
| 阳虚体质怎么调理 | 阳虚体质、手脚冰凉、痛经 |
| 阴虚体质怎么调理 | 阴虚火旺、手脚心热、失眠 |
| 气虚体质怎么调理 | 气虚体质、容易疲劳、易感冒 |
| 血瘀体质的症状和调理 | 血瘀体质、瘀斑、痛经 |
| 气郁体质怎么调理 | 气郁体质、梅核气、胸闷 |
| 特禀体质（过敏体质）怎么办 | 过敏体质、鼻炎、湿疹 |
| 九种体质对照表 | 九种体质、体质对照表 |
| 平和体质怎么保持 | 平和体质、养生 |

每篇结构固定：自查清单 → 成因 → 大白话调理（吃/动/睡/忌）→ FAQ（带 JSON-LD FAQPage 结构化数据，可吃搜索引擎富摘要）→ 测试 CTA + 相关阅读内链。改内容：编辑 `articles/build.py` 后运行 `python3 articles/build.py`。

## 上线清单（待办）

- [x] 工具页 01 完成
- [x] 10 篇长尾词文章 + 文章列表页 + sitemap.xml
- [x] 已推送公开仓库 lukecheng-csu/tcm-toolbox，GitHub Pages 已开启
- [x] SITE_URL 已设为 GitHub Pages 域名（articles/build.py）
- [x] 自定义域名上线：https://tizhi.cloudworkflowdone.com （Cloudflare 橙云代理 → GitHub Pages，大陆直连可达）
- [ ] 换正式短域名时：Cloudflare 加记录 + build.py 改 SITE_URL 重跑 + Pages 改 cname
- [ ] 备选：腾讯云 CloudBase 静态托管（国内访问快，但需备案域名）
- [ ] 上线后提交 Google Search Console + 百度站长平台收录（带上 sitemap.xml）
- [ ] 流量稳定后申请 Google AdSense，挂广告位（现有 11 个内容页起步，后续按 Search Console 数据补词）

## 变现路径

1. **AdSense 广告**：内容页 + 结果页广告位
2. **联盟佣金**：推荐养生类付费产品/课程
3. **自有业务导流**（最值钱）：体质测试 → 「想知道怎么调理？」→ 厚朴中医学堂 / 小红书 / 小程序打卡

## 免责声明

工具为简化版自测，仅供健康参考，不构成医疗诊断。
