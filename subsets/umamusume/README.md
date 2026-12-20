# 赛马娘 · umamusume

[使用版 CSV](../../merged/umamusume.csv) · [返回 MyTermBase](../../README.md)

2026-12-20 核对了 [Cygames 日文官网角色页](https://umamusume.jp/character/)的 175 个日文全名（主名单 146 人，其他角色 29 人）和 [15 个育成剧本](https://umamusume.jp/contents/game/scenario/)。不同服装共用角色名。另选录动画、漫画角色和常见技能。

- [characters/](characters/) 分为官网主名单、其他角色、衍生作品角色和昵称。
- [game/](game/) 分为训练与支援卡、赛事与跑法、剧本、技能。
- [basic.csv](basic.csv) 包含作品、学园、队伍、活动与道具。

优先采用简中玩家社区通行译名。例如「ヴィブロス」译作「[强击](https://wiki.biligame.com/umamusume/强击)」，「ヴェニュスパーク」沿用[玩家汉化](https://www.bilibili.com/opus/893851714438823956)中的「卓芙」。参考[赛马娘 Wiki](https://wiki.biligame.com/umamusume/中日文对比表)及[萌娘百科译名对照表](https://moegirl.uk/赛马娘_Pretty_Derby/译名对照表)。

从仓库根目录构建并检查官网名单。下载的 HTML 仅用于本地校验。

```sh
python merge.py umamusume
curl -fsSL https://umamusume.jp/character/ -o merged/official.html
python subsets/umamusume/check_roster.py merged/official.html
```
