# lovelive

[使用版 CSV](../../merged/lovelive.csv) · [返回 MyTermBase](../../README.md)

**「ラブライブ」统一译为小写 `lovelive`。** 复合标题也遵循这个规则，例如「ラブライブ！サンシャイン!!」译为「lovelive! Sunshine!!」。

## 分表

- [characters/](characters/) 收录 μ's、Aqours、虹咲、Liella!、莲之空、学园偶像音乐剧和 BLUEBIRD 的主要角色、部分对手与配角，以及常用称呼。常见的姓与名分写形式单独收录。词条数包含不同写法。
- [titles.csv](titles.csv) 收录作品标题、衍生作和游戏名。
- [groups.csv](groups.csv) 收录组合、小队和常用简称。
- [schools.csv](schools.csv) 收录学校、社团与相关地点。
- [glossary.csv](glossary.csv) 收录演唱会、应援、游戏和常用语。

从项目根目录运行 `python merge.py lovelive` 即可更新这一份词库。用 `python merge.py lovelive --check` 检查输出。

## 资料

日文原名参考[系列官网](https://www.lovelive-anime.jp/)、[虹咲](https://www.lovelive-anime.jp/nijigasaki/about_nijigasaki.php)、[Liella!](https://www.lovelive-anime.jp/yuigaoka/member/)、[莲之空](https://www.lovelive-anime.jp/hasunosora/member/)、[学园偶像音乐剧](https://www.lovelive-anime.jp/musical/music.php)和 [BLUEBIRD](https://www.lovelive-anime.jp/lovehigh/)。简中译名参考 [LLWiki](https://llwiki.org/zh/) 和[萌娘百科](https://moegirl.uk/Template:LoveLive!系列全)的社区用法。

角色简称可能因语境产生歧义。比如「ダイヤさん」在赛马娘词库中指里见光钻，本库收录「黒澤ダイヤさん → 黑泽黛雅小姐」以区分角色。
