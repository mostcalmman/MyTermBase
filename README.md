# Umamusume Term Base · 赛马娘术语库

用于沉浸式翻译的日文 → 简体中文词库。**[下载合并 CSV](https://raw.githubusercontent.com/mostcalmman/Uma-Term-Base/main/merged/zh_Hans_merged.csv)** · [浏览分类源文件](zh_Hans/)

截至 2026-12-20，共 864 条。已按 [Cygames 日文官网角色页](https://umamusume.jp/character/)核对 175 个日文全名，包含主名单 146 人及其他角色 29 人。另收录部分动画、漫画角色和昵称，以及[全部 15 个育成剧本](https://umamusume.jp/contents/game/scenario/)、常用育成术语、赛事和代表性技能。不同服装共用角色名。未穷举路人角色和全部技能。

## 在 Chrome 中使用

1. 下载 [zh_Hans_merged.csv](merged/zh_Hans_merged.csv)。如浏览器直接显示文本，可按 Ctrl+S 保存为 CSV。
2. 打开沉浸式翻译的「设置 → AI 术语库 → 我的术语库 → 新建术语库 → CSV 导入」，选择合并文件，命名并保存。
3. 启用新库，目标语言选「简体中文」，使用支持术语库的 AI 翻译服务。更新时先导出旧库备份，再停用旧版，避免同一原文出现多种译法。

只需导入合并文件一次。仓库有更新时需重新导入。若「先行」「根性」等词影响其他主题的翻译，可在词库内将适用网站从 `*` 改为常用站点。扩展会跳过部分网页元素，术语只作用于送去翻译的文本。详见[沉浸式翻译说明](https://immersivetranslate.com/zh-Hans/docs/advanced/)。

## 分类维护

只编辑 `zh_Hans/` 下对应的源文件。所有 CSV 均为 UTF-8，表头为 `source,target,tgt_lng`，简体中文使用 `zh-CN`。

| 文件前缀 | 内容 |
| --- | --- |
| name | 日文官网主名单，按官网顺序排列 |
| npc | 官网其他角色、游戏原创角色和相关人物 |
| media | 动画、漫画、剧场版角色及称呼 |
| alias | 昵称、略称、带职务的称呼 |
| basic | 作品、学园、队伍、活动与道具 |
| training | 属性、适性、因子、训练与支援卡 |
| scenario | 育成剧本名、简称与专属机制 |
| race | 跑法、赛道、赛事与赛场 |
| skill | 常见技能名 |

### 译名原则

**简中玩家社区的通行译名优先。** 官网用于核对日文原名和角色名单。官方中文译名与广泛使用的社区译名不同时，采用社区译名。例如「ヴィブロス」译作「[强击](https://wiki.biligame.com/umamusume/强击)」，「ヴェニュスパーク」沿用[玩家汉化](https://www.bilibili.com/opus/893851714438823956)中的「卓芙」。

判断用法时，交叉参考玩家攻略、汉化作品、[赛马娘 Wiki](https://wiki.biligame.com/umamusume/中日文对比表)和[萌娘百科译名对照表](https://moegirl.uk/赛马娘_Pretty_Derby/译名对照表)。若多种译法并存且没有明显共识，优先保留本库已有译名。新增词条可参考官方译名或暂译。修改全名时也要检查昵称与称呼。

### 构建与校验

需要 Python 3.9 或更高版本，仅用标准库。仓库根目录下运行以下命令。

```sh
python merge.py zh_Hans
python merge.py zh_Hans --check
```

也可使用原有命令 `bash merge.sh zh_Hans`。脚本检查列数、表头、空值、首尾空白、语言和重复原文，按原文长度降序输出。提交时同时包含分类源文件和生成的 `merged/zh_Hans_merged.csv`。请勿直接修改合并文件。

要复核官网是否新增角色，可下载最新的日文角色页并检查全名。HTML 仅用于本地校验。

```sh
curl -fLsS https://umamusume.jp/character/ -o merged/official.html
python merge.py zh_Hans --check --roster merged/official.html
```

## English

Japanese to Simplified Chinese glossary for Umamusume. Import the [merged CSV](merged/zh_Hans_merged.csv) into Immersive Translate's AI glossary and select Simplified Chinese. Edit the category CSVs in `zh_Hans/`, rebuild with `python merge.py zh_Hans`, then commit the sources and merged CSV together.

反馈与贡献欢迎提交 Issue 或联系 kitawhite01@gmail.com。
