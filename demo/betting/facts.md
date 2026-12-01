# 所有"稳赢"下注法 · 事实清单（2026-11-18）

标记：✅ 可证 ｜ ⚠️ 传说/有争议（旁白已加"据说/流传"）｜ 🧮 本片模拟（画面标"示意·模拟"）
详细原文与链接：research_notes.md

| 拍 | 旁白里的说法 | 级别 | 出处 |
|---|---|---|---|
| B01/B08 | 倍投达成率约 89%，平均仍亏；五种策略平均亏损 ≈ 下注总额 ÷ 37 | 🧮 | sim2.py：本金 1000、目标 +100、单注上限 500、欧洲轮盘押红、每种 40 万场。倍投 88.9%/−22.0（总额÷37=22.3）；斐波那契 87.3%/−40.2；达朗贝尔 86.3%/−43.9；反马丁格尔 75.9%/−158.9；平注 58.2%/−360.2 |
| B08 | 倍投十次赢九次各赚 100；输的那次 1000 本金全没 | 🧮 | sim2 同条件：成功 88.9% 均 +100；失败 11.1% 每次均亏 1000.0（单注上限+本金耗尽） |
| B10 | 每注期望 −1/37，与押多少无关 → 总亏损 = 总下注 × 1/37 | ✅ | 期望线性；Wizard of Odds 模拟：亏损/下注 恒等于庄家优势 |
| B02 | 卡萨诺瓦玩马丁格尔输掉大笔钱，卖了情人 M.M. 的钻石 | ✅ | Histoire de ma vie：« Jouant à la martingale, j'ai perdu des très grosses sommes ; j'ai vendu … tous ses diamants »（research_notes §1） |
| B03 | 连输十把概率 (19/37)^10 ≈ 0.13%；10 元起押第 11 把须押 10240 | ✅ 计算 | 18/37、19/37 见 Wizard of Odds / Wikipedia Martingale |
| B03 | 1913-08-18 蒙特卡洛连开 26 把黑，赌场进账数百万法郎 | ⚠️ | 最早出处 Huff & Geis《How to Take a Chance》(1959) pp.28–29："enriched the Casino by some millions of francs"；未见 1913 年当时报道 → 旁白用"据说" |
| B04 | 斐波那契：输进一格、赢退两格 | ✅ | arXiv 1911.03008 |
| B05 | 达朗贝尔：输 +1 赢 −1；22 赢 28 输仍 +1 单位 | ✅ | Wizard of Odds：net win = W − D(D+1)/2，D=6 → 22−21=+1 |
| B06 | 达朗贝尔相信"正面越多越该出反面" | ✅ | Opuscules mathématiques 卷 2（1761），Gorroochurn《Errors of Probability in Historical Context》 |
| — | Croix ou Pile 把"两次至少一次正面"算成 2/3（应为 3/4） | ✅ | Encyclopédie 卷 IV（1754）pp.512–513 |
| B06 | 系统只是借他的名字 | ✅ | Gorroochurn；他从未发表下注法 |
| B07 | 反马丁格尔（Paroli）连赢 3 把重置；(18/37)^3 ≈ 11.5% | ✅ 计算 | Merriam-Webster "paroli"；Wizard of Vegas 论坛 |
| B10 | 欧洲轮盘 37 格（0–36），押红 18 赢 19 输，庄家优势 1/37 ≈ 2.70% | ✅ | Wizard of Odds 轮盘页 |
| B10 | 可选停止定理：只凭过去信息决定押注与停止，改变不了期望（有界条件现实都满足） | ✅ | Wikipedia Optional stopping theorem；Halley Tech；Wizard of Odds 模拟：亏损/下注 恒等于庄家优势 |
| B11 | 索普《击败庄家》1962 年出版；十点计数 | ✅ | Wikipedia Edward O. Thorp；UCI 图书馆 Thorp 展 |
| B11 | 首次实战：Kimmel 出资 1 万美元，一个周末赢约 1.1 万（里诺/太浩湖） | ✅ | research_notes §6 |
| B11 | 赌场改用多副牌发牌盒、勤洗牌；索普戴假胡子、墨镜伪装 | ✅ | Newsweek（Blackjack Ball 报道）；Wikipedia Thorp："disguises such as wraparound glasses and false beards" |
| B12 | 2023 鸡西网赌案："由于游戏输赢概率被网赌团伙操纵，长期赌博的赌客总胜率仅为5%" | ✅ | 新华网 2023-05-17 news.cn/2023-05/17/c_1129620996.htm；央视网同日转载 |

不用的说法："白永远赢"（v4 删，为控时长；无可追溯出处）；martingale 词源（两说，无定论）；查尔斯·威尔斯用了倍投（只有弱来源）；贾格尔具体年份（1873/1875/1880 三说）。
