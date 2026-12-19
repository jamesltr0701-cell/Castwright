# Castwright

<p align="center"><img src="docs/assets/castwright-hero-banner.png" alt="Castwright — 选角、服化与人物卡" width="100%"></p>

[Wright Family](https://github.com/jamesltr0701-cell/Wright-Family/blob/main/README.zh-CN.md)　·　[English](README.md)

> 从第一次选角到交给剧组的人物卡。

可以从选角、肖像或现有参考开始。探索卡正面可保留头部，方便比较身材比例。导演定下造型后，正式卡默认用 **Compact**，需要五角度时明确说 **Classic**。装一次就能用两种。

## 试一场戏

```text
$castwright 设计夜班前台。先看到卷起的袖口，再看到脸，也要能认出是她。给我探索卡和独立肖像两条提示词，只交文字。
```

已有图时可以说 `$castwright 只验收 Compact，对比肩宽、手腕接口和鞋底线，不改图。` [选角](skill/castwright/references/casting.md)管身份与服化，[Compact](skill/castwright/references/compact.md) 和 [Classic](skill/castwright/references/classic.md) 各有完整排版规范。

## 安装

```text
$skill-installer install the skill from https://github.com/jamesltr0701-cell/Castwright/tree/main/skill/castwright
```

安装后在新对话里使用 `$castwright`。

如需沿用旧工作流，下面两个入口仍可独立安装。已安装 Castwright 就不需要另装。

## Character Board 兼容入口

| | Compact 新版 | Classic 经典版 |
| --- | --- | --- |
| 安装目录 | [`skill/character-board/`](skill/character-board/) | [`skill/character-board-classic/`](skill/character-board-classic/) |
| 调用名 | `$character-board` | `$character-board-classic` |
| 默认画幅 | 4:3 横版 | 2:1 横版 |
| 脸部 | 默认正面平视、自然闭口，按特征需要轻微偏转 | 大幅主肖像与四个表情肖像 |
| 身体 | 中间颈部以下正面身体，右侧含头背面全身 | 正面、侧面、背面、俯视与仰视全身 |
| 排版 | 左侧胸像，两幅身体用满可用高度 | 左侧表情，中央身体研究，右侧大肖像 |
| 背景 | 中性灰 | 克制纯色，默认柔和象牙白 |
| 适合 | 集中画面面积呈现脸部及正背面身体细节 | 在一张图中查看更多角度与表情 |

旧版多视图排版保留为独立的 Classic。现有 `character-board` 安装路径采用新版 Compact。两者可以任选，也可以同时安装；调用名不同，互不依赖。

## 旧版入口（可选）

安装新版 Compact：

```text
$skill-installer install the skill from https://github.com/jamesltr0701-cell/Castwright/tree/main/skill/character-board
```

安装经典版 Classic：

```text
$skill-installer install the skill from https://github.com/jamesltr0701-cell/Castwright/tree/main/skill/character-board-classic
```

也可以将选中的整个目录复制到项目的 `.agents/skills/` 下，保留对应目录名和其中的 `LICENSE`、`NOTICE`。已有同名安装时，通过原来的更新方式替换，不再并列安装第二份同名 Skill。

附上角色参考图，按需提供人物名和简短介绍，再调用对应 Skill：

```text
$character-board
用这张参考做一张中性灰底的4:3人物卡。
保留脸、服装与机械身体设计。
```

```text
$character-board-classic
用这张参考做经典2:1多视图人物卡。
人物名：林。安静、务实的维修技师。
```

写实来源保持写实，风格化来源保持其原有画风。多张参考分别负责脸、服装或身体设计时，应说明职责。两个 Skill 都不会自动启动视频生成、Framewright 编译或剪辑工程操作。

## 从探索到正式 Compact

可以独立使用，也可接收 Castwright 的造型探索。探索卡中间可以保留头部，方便判断头身、肩宽和正背比例。独立 Portrait 只按获准用途参考，选作宣传候选不等于批准替换正式身份或公开发布。

- **只评估**：“这张带头的探索卡能用吗？”先看造型，再说明离正式卡还差什么，保留原图。
- **已授权排版**：“只把中间正面裁到领口，不重画。”在新副本上非生成式处理。保持颈肩接口、原身体尺度、左侧肖像和完整背面，再查正背对齐。
- **需要决定**：头发挡住了领口，或要移动机械接口才能裁干净。说明风险，导演可保留原图或批准具体修复。排版许可不含结构重画。

可选的[只读像素检查](skill/character-board/scripts/check_crop.py)用于核对矩形编辑区外是否变化，不能判断领口是否自然。高清便于核对发丝、面料和接口，是否改善视频一致性仍需受控对照。

## 参考范围

Compact 会逐栏检查头部。左侧是唯一可见的脸，中间正身在领口处裁切，上方留灰，右侧保留完整后脑和发型。正背身从鞋底往上比对膝、骨盆和肩线，双手空置。换装和返修时，还会对照原图和已确认的设定检查其他部位是否意外变化。发现问题会标明位置和建议修法，额外付费重试需要另行授权。

人物卡能整理已有依据，不能证明未展示的侧脸、牙齿、身体或机械结构。未知部分的补全仍需审阅；生成结果在接受前是候选，不覆盖原参考。排版与文本核对不等于已经验证后续图像／视频的身份漂移更低。

Compact 会单独检查身材比例。即使正背身完全对齐，也要对照同年龄阶段的角色设定检查头肩关系、躯干和腿长、四肢粗细。换装和返修沿用已确认的体型。只有肖像时会说明哪些比例是推定的，不用放大的脸和裁切的身体拼算头身比。

## 仓库与相关项目

Castwright 与两个兼容入口的可编辑源为本仓库 `skill/` 下对应目录。公开说明和矢量／PNG banner 一并保存；私人制作材料、角色图片与本地验证记录不进入发布包。已退役工具保留于 Git 历史，不再作为当前安装入口。

[Framewright](https://github.com/jamesltr0701-cell/framewright)负责导演意图到影视生成提示词的编译；[Playwright](https://github.com/jamesltr0701-cell/Playwright)负责编剧与表演蓝图。Character Board 可以独立使用。

## 授权与署名

Castwright 与 Character Board采用与 Framewright、Playwright 相同的 [Apache License 2.0 + Commons Clause License Condition v1.0](LICENSE)。这是 **source available／源码可见** 的授权；两种排版适用同一条款，各自安装目录均含完整 `LICENSE` 与 `NOTICE`。

再分发 Skill 时保留项目归属和适用授权通知，详见 [NOTICE](NOTICE)。使用它制作角色图片、影片、广告等创作作品，不要求因此在作品中署名 Tairan Li。
