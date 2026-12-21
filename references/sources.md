# 来源的用途和边界

| 要回答的问题 | 优先依据 | 不能由此推出 |
|---|---|---|
| 行星在哪里、是否逆行 | [Swiss Ephemeris 编程说明](https://www.astro.com/swisseph/swephprg.htm) 的 `swe_calc_ut`、地心视位置及速度；重要日期用 [JPL Horizons](https://ssd.jpl.nasa.gov/horizons/manual.html) 核对 | 人的决定、运气或因果 |
| 天干关系和藏干 | [lunar-python](https://github.com/6tail/lunar-python) 的 `LunarUtil.SHI_SHEN`、`ZHI_HIDE_GAN`；用五行生克和阴阳异同复核 | 一辈子的财富、感情或行业 |
| 古籍原话、占星作者观点 | 实际读过的可定位版本、原文影印页或有可靠底本的全文，核上下文 | 仅从书名、摘要、二手转述或语言模型记忆补出引号内的文字 |
| 传统象征与实践 | 先标体系、前提与分歧，再用日常情境举例 | 经科学验证的个体预测，或替人做重大选择 |

## 可复现的校验样本

[JPL 水星三日查询](https://ssd.jpl.nasa.gov/api/horizons.api?format=text&COMMAND=%27199%27&OBJ_DATA=%27NO%27&MAKE_EPHEM=%27YES%27&EPHEM_TYPE=%27OBSERVER%27&CENTER=%27500%40399%27&START_TIME=%272026-12-20%27&STOP_TIME=%272026-12-22%27&STEP_SIZE=%271%20d%27&QUANTITIES=%2731%27&CSV_FORMAT=%27YES%27)：Mercury 199，Earth 399 地心，DE441，量 31 的 `ObsEcLon`。2026 年 12 月 20、21、22 日 00:00 UT（北京时间 08:00）为 260.9782359°、262.5356625°、264.0959114°。这是回归样本，不是可外推的逆行日历。跨 360° 要先消除角度回绕；靠近停驻要加密观测，不能靠两日差值报转向时间。

## 引用规则

书目只作找资料的线索，不代表已核阅或可直接署名引用。占星可查 Robert Hand 的 *Planets in Transit*、Howard Sasportas 的 *The Twelve Houses*、Sue Tompkins 的 *Aspects in Astrology*、Stephen Arroyo 的 *Chart Interpretation Handbook*、Liz Greene 的 *Saturn: A New Look at an Old Devil*。子平可按问题查《子平真诠》的月令与格局、《穷通宝鉴》的调候、《滴天髓》的五行气势、《三命通会》《渊海子平》的术语与案例。

直接引文留书名、版本或底本、卷章、页码或可定位网址，分清正文、注解与后人增补。逐字核对；转述标明转述，自译标明自译。没有看到原文，不能写「古书说」「某作者认为」。用户要求必须直引，缺来源时请对方给该页或版本，先不出挂名稿。若只是一般科普，删去未核的归因后用可复核的定义重写。

不同排盘工具采用同一库不算独立互证；出现歧义保留不同口径或暂缓。所有链接只用于公开资料查询，严禁上传私人案例。核验单只写本次实际使用的来源，不把本页书单贴作参考文献。
