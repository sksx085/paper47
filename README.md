# Paper47 科研论文写作

一个面向 Codex 的中文 Skill。用论文草稿、文献和实验结果完成 **13 个模块、47 项任务**，从提出研究问题到逐条回复审稿意见。

[查看 47 项任务](skills/paper47/SKILL.md#选择任务) · [项目工作流](skills/paper47/references/workflow.md) · [下载发布版](https://github.com/sksx085/paper47/releases/latest)

## 安装

**在 Codex 对话中粘贴下面这行即可安装。**

```text
$skill-installer https://github.com/sksx085/paper47/tree/main/skills/paper47
```

安装后新开一段对话，输入 `$paper47`。若暂时找不到，重启 Codex 后再试。

也可以任选一种本地安装方式。已经安装的用户无需重复安装。

- **macOS**　下载 [Install-Paper47.command](https://github.com/sksx085/paper47/releases/latest/download/Install-Paper47.command)。在终端输入 `/bin/bash `，保留末尾的空格，拖入下载的文件，按回车。安装程序离线运行，遇到同名目录会保留原内容。
- **手动安装**　下载 [paper47.zip](https://github.com/sksx085/paper47/releases/latest/download/paper47.zip)，解压后将整个 `paper47` 文件夹放入用户目录下的 `.agents/skills/`。确认最终路径为 `~/.agents/skills/paper47/SKILL.md`。

## 试一试

将材料交给 Codex 后，直接说明想得到什么。也可以用编号指定任务。

```text
$paper47 对照表 2，检查摘要里“在所有数据集上显著领先”是否成立，给一句可替换的英文。
```

```text
$paper47 P01-02 仅根据这三篇论文找研究缺口，注明原文位置和可能的反例。
```

```text
$paper47 P12-02 对照会议稿和期刊稿，分清哪些是旧实验，哪些是新增贡献。
```

```text
$paper47 第 46 项。根据审稿意见和修订稿写英文回复，把尚未完成的实验留在待办中。
```

如果只想得到可复用的指令，可以说「给我 P06-04 的完整提示词」。按编号和按自然语言调用使用同一份任务说明。

## 核查示例

假设同一测试集上的准确率从 80% 提高到 84%。[P06-04](skills/paper47/references/06-results.md#p06-04-核对数据比较口径与统计表述) 会区分 **4 个百分点** 和 **5% 的相对提升**。只有两项准确率时，无法据此判断统计显著性。若要写“所有数据集均领先”，还需逐一核对其余数据集、指标方向和比较条件。

一般写作任务按需读取相应模块。选题比较另附[计分工具](skills/paper47/scripts/score_topics.py)，仅需 Python 3 标准库。它按六项权重复算得分，资料缺失时给出可能范围。评分依据及局限见 [P01-03](skills/paper47/references/01-topics.md)。

## 来源与范围

设计参考教育学苑的[微信文章及配图](https://mp.weixin.qq.com/s/-lhEMwYsljFsTlnB5k6WXA)。前 5 项根据公开示例改编，第 6 至 39 项按公开目录的用途独立编写，第 40 至 47 项为本项目自行设计的投稿和返修任务。仓库不含原文提及的完整电子文档。

研究者负责确认数据、引文、作者声明与最终稿。使用未公开材料时，请遵守适用的保密和投稿要求。

## 本地打包

在仓库根目录运行 `python3 tools/build_release.py`。脚本检查 47 项任务的编号和相对链接，在 `dist/` 下生成 ZIP、macOS 安装程序和 `SHA256SUMS` 校验清单。发布版可在三个文件所在目录运行 `shasum -a 256 -c SHA256SUMS` 核验。
