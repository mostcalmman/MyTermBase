# MyTermBase

为沉浸式翻译维护的日文 → 简体中文术语库。每个主题都是独立子集，按需下载，分别启用。

| 子集 | 词条 | 内容 | 导入文件 |
| --- | ---: | --- | --- |
| [赛马娘 · umamusume](subsets/umamusume/) | 864 | 角色、昵称、育成、赛事、技能与剧本 | [下载 umamusume.csv](https://raw.githubusercontent.com/mostcalmman/MyTermBase/main/merged/umamusume.csv) |
| [lovelive](subsets/lovelive/) | 526 | 角色、组合、学校、作品、演出与游戏 | [下载 lovelive.csv](https://raw.githubusercontent.com/mostcalmman/MyTermBase/main/merged/lovelive.csv) |

## 在 Chrome 中使用

1. 保存上表中所需的 CSV。如果浏览器直接显示文本，按 Ctrl+S 保存。
2. 在沉浸式翻译的「设置 → AI 术语库 → 我的术语库」中选择「新建术语库 → CSV 导入」。每个文件单独建库，保存并启用。
3. 选择简体中文和支持术语库的 AI 翻译服务。可按网站限制各库的适用范围，避免同名词在不同作品中冲突。

GitHub 更新后需手动同步。建议先导出现有词库备份，再更新对应的库。若需移除上游已删除的词条，可新建一份词库并停用旧版。扩展可能跳过部分网页元素，详见[沉浸式翻译说明](https://immersivetranslate.com/zh-Hans/docs/advanced/)。

原 Uma-Term-Base 的 `merged/zh_Hans_merged.csv` 已更名为 `merged/umamusume.csv`。迁移时赛马娘的词条和排序均未改变。已有用户无需重复导入。

## 如何维护

只编辑 `subsets/` 下的分类 CSV，提交时带上该子集生成的 CSV。示例目录如下。

```text
subsets/
  umamusume/
    characters/roster.csv
    characters/npc.csv
    game/races.csv
    basic.csv
  lovelive/
    characters/muse.csv
    characters/aqours.csv
    groups.csv
    titles.csv
merged/
  umamusume.csv
  lovelive.csv
```

`subsets/` 下每个一级目录对应一份独立产物。内部可继续嵌套目录。构建会递归收集该子集内的 CSV，按原文从长到短排列，写入 `merged/<子集名>.csv`。全量构建也逐库输出，不生成跨主题总表。

新增子集时，用小写英文字母、数字、下划线或连字符命名目录，例如 `subsets/example/`。新建至少一份含数据的 UTF-8 CSV。表头和行格式如下。

```csv
source,target,tgt_lng
ラブライブ,lovelive,zh-CN
```

优先采用简中社区广泛接受的译名。多种译法并存且无明显共识时，尽量保留已有译名。修改全名时同步检查昵称、称呼和复合标题。

## 构建和检查

使用 Python 3.9 或更新版本，只依赖标准库。可在项目根目录运行下列命令。

| 用途 | 命令 |
| --- | --- |
| 分别构建全部子集 | `python merge.py` |
| 只更新一个子集 | `python merge.py lovelive` |
| 检查全部产物、遗漏及残留文件 | `python merge.py --check` |
| 只验证赛马娘 | `python merge.py umamusume --check` |
| 运行测试 | `python -m unittest discover -s tests -v` |

也可使用 `bash merge.sh`，参数与 Python 入口相同。旧命令中的 `zh_Hans` 请改为具体的子集名。脚本检查表头、空值、列数、首尾空白、目标语言和各子集内部的重复原文。不同子集可以独立定义同一原文。

## English

MyTermBase maintains separate Japanese-to-Simplified-Chinese glossaries for Immersive Translate. Import one file per glossary from [merged/](merged/). Edit CSV files under [subsets/](subsets/) and run `python merge.py` to rebuild each glossary independently.

欢迎提交 Issue 或联系 kitawhite01@gmail.com。
