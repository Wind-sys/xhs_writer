# lisa 的小红书写作间 2.0

`lisa-xhs-writer` 帮星座运势与八字分析博主 lisa 写中文小红书笔记。选题围绕感情、事业、人际关系和健康。单篇讲透一个现实选择，综合运势兼顾四个方向。健康只谈压力、睡眠和精力恢复，不用命盘诊断或预测疾病。

## 直接试试

> 用 lisa 的口吻，写一篇小红书《月亮星座和吵架后的独处时间》。写给想静一静、又怕被误会冷战的人。

> 八字里的正财和偏财，能不能直接理解成工资和副业？写成 5 页小红书图文，最后一页给一个反例。

> 把下面这段已匿名的八字职场分析改成小红书，只要 200 字正文。保留原文判断的前提，给一句开会时能直接用的话。素材：……

完整笔记默认提供 3 个备选标题、封面短句、正文、`lisa` 署名和话题。要轮播就说「做成几页图文」，页数含封面。可以单独要选题、标题或某一页。只生成文案，不自动发帖或出图。

## 怎么给素材

写周运、月运时，给出时段、星座和关注点；有核对过的星历或解读就贴上，并注明太阳或上升等口径。没提供星历先在本地查。写八字科普只需给问题；案例请先去掉身份和出生资料，只保留获准公开的必要关系及条件。

## 先核后写

完整稿末尾另附「作者核验单（不发布）」，列实际使用的依据、来源、口径、限制及纠错结果。正文用日常话说明关键关系，不把传统象征写成经科学验证的个人预测。发现错误前提会纠正；关键资料查不到则暂缓。单独要标题或正文，核验仍照做。

> 帮 lisa 核对「2026 年 12 月 21 日水逆」再写小红书，按北京时间，不能联网。

> 审一下这份周运。标出哪里把大众天象写成了个人结论，给我能替换的句子。

具体见 [核验流程](references/fact_check.md)、[资料和引用边界](references/sources.md)、[十二星座写法](references/astrology/transits.md) 与 [十神关系表](references/bazi/ten_gods.md)。书目是查考方向，并不表示已经校勘全部原著。未核实原文时不直引。

## 项目使用

当前 `project` 工作区通过 `.comate/skills/lisa-xhs-writer/SKILL.md` 读取 [源码](SKILL.md)。独立使用时应把 `SKILL.md`、`references/`、`scripts/` 和 `README.md` 一起放在目标工作区的 `.comate/skills/lisa-xhs-writer/` 下。变更触发描述时同步项目入口。

本地脚本不收集生辰，不需要在线接口。以下命令从仓库根运行。建议用 Python 3.12 独立环境安装 [依赖](scripts/requirements.txt)，或用 `uv`（首次准备依赖可能联网，之后可加 `--offline`）：

```sh
uv run --no-project --python 3.12 --with-requirements scripts/requirements.txt python -B scripts/verify_astrology.py --date 2026-12-21 --planet 水星 --expect 顺行
uv run --no-project --python 3.12 --with-requirements scripts/requirements.txt python -B scripts/verify_bazi.py --day 甲 --other 丁 --expect 伤官
uv run --no-project --python 3.12 --with-requirements scripts/requirements.txt python -B -m unittest discover -s evals
```

`--expect` 与实际结果冲突时返回非零并给出核验结果。天象脚本核对指定时刻，不求精确停驻时刻；当前工作区另可调用 `zodiac-agent-harness` 检索公众事件区间。`bazi-agent-harness` 可作为已匿名分析的上游，未校勘的调候表不可引作古籍或据此取用。两个相邻项目不是独立运行这两个脚本的必需依赖。

[试写用例](evals/evals.json) 使用公开话题和虚构素材，适合调整口吻后复测。
