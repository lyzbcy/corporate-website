# AGENTS.md — 捞鱼工作室官网（corporate-website）维护规范

> 本文件写给 AI agent（也为人类协作者）：在本仓库做任何更新前，先读完本规范。
> 目标：任何人/任何 AI 来更新这个站，产出风格、数据口径都保持一致。

## 站点结构（Jekyll + agency 主题）

- `_portfolio/*.md` — 作品档案（核心数据源），文件名格式：`YYYY-M-D-作品标题.md`
- `_includes/` — 首页区块模板；`projects.md` — 归档索引页（自动渲染，不要手写条目）
- `_sass/layout/*.scss` — 分组件样式；`assets/img/作品集/<作品名>/` — 作品配图
- 部署：push `main` → GitHub Actions（`.github/workflows/jekyll.yml`）自动构建上线。
  GitHub 直连失败时用代理推送：`git push https://gh-proxy.com/https://github.com/lyzbcy/corporate-website.git main`

## 新增作品（最重要）

1. **文件名日期 = 对应代码仓库的首次提交时间**（不是想法时间、不是上线时间）：
   - 本地仓库：`git log --reverse --format=%ci | head -1`
   - GitHub 仓库：API `/repos/lyzbcy/<repo>/commits?per_page=1` 读 Link 头 `rel="last"` 页取首提交
   - fork 的仓库按建档时间记（首提交属于上游作者），并在正文注明"开源项目定制分发"
   - 无仓库的作品（工作项目等）按实际开始日期，不强行对齐
2. **frontmatter 必填字段**：`title` / `subtitle` / `category` / `caption.{title,subtitle,thumbnail}` / 五维打分
3. `category` 取值：`tool`（妙妙工具）/ `personal`（个人作品）/ `school` / `team` / `work`（打工项目）

## 打分规范（五维 + 总分）

```
score_value          价值      0-100
score_difficulty     难度      0-100
score_completeness   完成度    0-100
score_innovation     创新      0-100
score_maintainability 维护性   0-100
total_score          ≈ 价值×0.25 + 完成度×0.25 + 创新×0.2 + 难度×0.15 + 维护×0.15（保留一位小数）
score_review         2-3 句评语：做了什么、强在哪、为什么没给满分
score_model          评估模型名（如 GLM-5.3、Codex（GPT-5）），谁评的写谁
```

- 不允许出现无打分的新作品（时间树/归档仍会收录，但首页精选按 `total_score` 取 top9、前 3 标 ⭐代表作，缺分会沉底）
- 打分要对得起数据：fork/搬运作品按"个人增量"给难度和创新分，并在评语说明

## 抖音视频挂载（多对多）

```yaml
douyin:
  - "7656857045957676338"   # 视频ID，可多条
```

- **一条视频可以介绍多个项目**（如 AI 项目周报视频同时挂 3 个作品）
- **一个项目可以有多条视频**
- 渲染规则：时间树/首页精选/归档角标取**第一个**视频；详情页正文把所有视频列全
- 视频链接格式：`https://www.douyin.com/video/<ID>`；封面图看板路径：`https://lyzbcy.github.io/img/douyin-covers/<ID>.jpg`（存在才可用）

## 渲染行为（改模板前先知道）

- 首页精选：`site.portfolio` 按 `total_score` 倒序取 9，前 3 加 ⭐代表作角标
- 时间树：按文件名日期倒序，四条轨迹（school/personal/team/work）可筛选
- 归档页 `/projects/`：从 frontmatter 自动生成搜索/筛选/排序，无需手维护
- 作品详情：modal 懒加载正文 + 独立页双入口，正文支持 Markdown + 内联 HTML

## 藏品库（/collection/）

- 页面为 `collection.md`，数据为 `_data/collection.yml`，样式为 `_sass/layout/_collection.scss`。
- 公开数据只写 `name`（中性化名）、`icon`（站内已有的 Font Awesome 图标类）和 `shelf`（货架层数）。展品静态陈列，不配置详情和操作入口。
- 藏品正文、与项目的对应关系、工程归档和下载包在私有仓库维护。公开仓库、站点数据、页面与作品档案只保留各自对外展示的内容，避免写入真实藏品身份、资料路径或私库地址。
- 修改后检查构建产物中的藏品页与相关作品页源码，并访问历史公开下载地址验证下架结果。

## 写作口径

- 正文结构参考现有作品：project-facts（四格速览）→ 解决什么问题 → 核心功能/关键设计 → 难点 → project-outcome（结果清单）
- 语气：第一人称、说人话、结果导向；不写营销腔
- 数字要可验证：播放量、集数、版本号来自数据看板/每日笔记，不确定就别写死
