> 按理说，已经装上了codex、claude-code，现在我们已经可以进行快乐的创作了，但是那都是小打小闹，不能稳定的输出高质量的视频，以及不能根据我们的要求随心所欲的优化视频内容。
>
> 因此，我们需要借助github开源的skill进行武装自己的工具库，我调研了几十种常见的skill，在经过长时间的使用之后，汇总了以下几个核心skill，以供参考
>



安装命令：

> codex安装skill：	npx skills add YT-smart/vibe-knowledge-video -a codex -g
>
> claude装skill：	npx skills add YT-smart/vibe-knowledge-video -a claude-code -g
>

## bb-video
地址：[https://github.com/BubbleBrainBB/BB-Video](https://github.com/BubbleBrainBB/BB-Video) 

功能：可指定内置的各种风格，比如水墨、孔版印刷、剪纸、皮影戏、地图等**16种风格**

<!-- 这是一张图片，ocr 内容为：BB VIDEO 一个用代码做视频的AGENT技能:不用剪辑软件,不用素材库. 每一帧都是HTML/SVG/CANVAS画出来的,只由时间决定的画面,在无界面 CHROME里逐帧渲染;配乐和音效用代码合成,最后由FFMPEG编码成MP4. ENGLISH 技能 做什么 技能 --横屏16:9,竖屏 讲解视频(旁白,字幕,垫底配乐),以及网站/APP/软件的宣传片,发布视频(卡拍配乐和音效) BB-VIDEO 9:16,37种画面风格 你只需要选一样:风格.旁白,分镜,配音,音乐,音效,排版,检查都交给AGENT. 样子 风格 一块无限大的手绘白板:手写字,箭头,KATEX公式,会说话会指的卡通人物;结尾拉远成带编号的"知识地图" 白板 WHITEBOARD 孔版印刷 专色套印,网点,轻微错版,一章一页杂志 RISO 手卷:笔触,印章,国画人物 INK  水墨 发布会动 LAUNCH 大字,产品界面,浅色/深色/品牌色舞台 折痕,明暗,纸展开成下一个画面 ORIGAMI 折纸 -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795757173792-b184a6c7-00c1-41b1-a618-e9d622990d4f.png)

<!-- 这是一张图片，ocr 内容为：样例 每种风格一支样片,都是用这个技脑做的(OF是了秒的片胶;带声音的完整MP4在细则A在细测5度和重.罗白是中文;四支网站直传片相 SWSMSMS 样片只有音乐. 白日依山尽味 GIVE EACH BOT A JOB 壮士行,何畏! 前有大蛇! 醉 大蛇 探路的人 TALENT SCOUT 白日依山尽:太阳横着远山一点点落下去 他走上前 拨剑一挥 大蛇断成两截路就通了 RISO GROK BOT 动态文字宣传片 WHITEBOARD刘邦斩白蛇(典故) INK 唐诗雀楼 完整视频 完整视频 画面取自其公开官网 完整视频 光被空气分子散射 GIVE EACH BOT A JOB 阳光看起来是白色其实混着彩虹的所有颜色 穿过大气时光会被空气分子散射 LAUNCH GROK BOT发布片 ORIGAMI.为什么天空是蓝色的 POP为什么天空是蓝色的 完整视频 完整视频 画面取自其公开官网和APP 完整视频 -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795757191558-86e0056f-e601-4994-9108-3697d05852b9.png)

## vibe-knowledge-video
地址：[https://github.com/YT-smart/vibe-knowledge-video](https://github.com/YT-smart/vibe-knowledge-video)

功能：专门做黑金风格

<!-- 这是一张图片，ocr 内容为：先看效果:运气的形状 以下是豆包,CLAUDE,CODEX,WORKBUDDY的四段样片.下方动图可直接预览;点击动圈或[完整视频,打开带声音 的完整MP4文件. 豆包10.5秒 CLAUDE.10秒 1873 100 192M 路上,有人不断撞上好运. 可一千颗落下来-运气,长出了形状. 人群点阵里的好运与霉运`完整视频 高尔顿板,落珠逐渐堆出形状.完整视频 WORKBUDDY.10秒 CODEX.10秒 谢硬币 把所有可能,放在一起. 连抛三次,全是正面. 从一枚硬币到连续正面.完整视频 硬币1024种可能分布图完整视频 -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795757235735-5325cd11-e297-4d4b-a717-316130144e15.png)

<!-- 这是一张图片，ocr 内容为：快速开始 1.安装SKILL 把下面这句话发给AI: 请帮我安装这个 SKILL:HTTPS://GITHUB.COM/YT-SMART/VIBE-KNOWLEDGE-VIDEO 安装及制作视频所需的环境由AI准备. 2.把需求交给AI 先做一个短样片: B 使用VIBE-KNOWLEDGE-VIDEO SKILL,做一个(运气的形状的知识科普视频. 横屏16:9,黑金纪录片风,无旁白,使用技能自带配乐. 先给我10秒样片,确认后再继续. 让AI帮你找选题: 使用VIBE-KNOWLEDGE-VIDEO SKILL,给我 10 个适合动画化的概率数学选题. 每个给出开头钩子,核心画面和结尾反转. 制作完整视频: 使用VIBE-KNOWLEDGE-VIDEO SKILL,把[生日惊论]做成约 2 分钟的视频. 先写分镜,核算每个数字,注明模型假设. 分镜确认后,先做开头30秒样片. -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795757249977-ea22dabd-2982-4322-8a7a-8029de366fb9.png)

## vibe-knowledge
地址：[https://github.com/andyhuo520/vibe-knowledge](https://github.com/andyhuo520/vibe-knowledge)

功能：统一整个开发流程

<!-- 这是一张图片，ocr 内容为：风格库:44套.8个家族 VIBE-KNOWLEDGE.风格库44套.8个家族 东方(7) 五十金 五十金 50金 五十 明身业点 18木刻增强档 01 古风 04水墨纸本 17青花增强档 21 留白极简 增强档 16敦煌壁画 36长卷增强档 暗场概念(7) 要多少钱,才有人动产 赏50金 50 50金 50 金 金 32发布会极简 15深色数学 20霓虹赛博 02星空光点 33极光 03  暗金线描 50 40装饰艺术金线 游戏(4) 获得50金! 信 30 RPG 对话框 05像素 31卡牌对战 38田园像素 剪辑与纪实(5) 50 直接翻五倍五十金 挑者手五十金,有一人持之,包子五十金,及明不败. 50金 -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795757280798-b83ad876-6f4c-4f5c-887d-8fa458f95e47.png)

<!-- 这是一张图片，ocr 内容为：安装 GIT CLONE HTTPS://GITHUB.COM/ANDYHUO520/VIBE-KNOWLEDGE.GIT CP-RVIBE-KNOWLEDGE/SKILLS/VIBE-KNOWLEDGE VIBE-KNOWLEDGE/SKILLS/AI-TEARDOWN //.CLAUDE/SKILLS/SKILLS/ VIBE-KNOWLEDGE 是本体;AI-TEARDOWN提供CINE渲染引擎,建工作区和配音脚本,两个都要装. :漳染用的PYTHON: PYTHON3-M VENV //.VENVS/CINE BK//.VENVS/CINE/BINE/BIN/PIN/PINSTALL NUMPY SCIPY PILLOW PLAYURIGHT 8& //VENVS/CINE/BINE/BIN/PYTHON -M PLAYWRIGHT INSTALL CHROMIUM-HEADLESS-SHELL, 再 EXPORT CINE_PYT/.VENVS/CINE/BIN/PYTHON. FFMPEG;OCR质检用MACOS 自带的VISION(需要 SWIFTC). (不要写进项目文 .配音:小米MIMO, 密钥放 MIMO_API-KEY 环境变量或~/.CONFIG/AI-TEARDOWN/MIMO.ENY 声音:NEW_FILM.PY --VOICE-REF你的录音.WAV(只用你本人或 件).默认音色是仓库自带的AI声音;想用自己的声音: 已获授权的声音). RENOISE MCP,注册和接入见上面的RENOISE一节. 增强档(可选): 然后在CLAUDE CODE里说: 做一期知识大赏:为什么假账总被数字1出卖? 第一次用会先打开本地[风格图鉴],介绍母版,风格和档位. -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795757305634-bccceaae-41d5-4a9f-b5f1-eb497f93dea8.png)

## video-shotcraft
地址：[https://github.com/Vincentwei1021/video-shotcraft.git](https://github.com/Vincentwei1021/video-shotcraft.git)

功能：做产品简介

<!-- 这是一张图片，ocr 内容为：安装 为 CLAUDE CODE 和CODEX 调校.最简单的方式是把仓库链接丢给你的 AGENT: 帮我安装这个 SKILL:HTTPS://GITHUB.COM/VINCENTWEI1021/VIDEO-SHOTCRAFT 或者用SKILLSCLI: NPX SKITLS ADD VINCENTWEI1021/VIDEO-SHOTCRAFT 或者手动安装: GIT CLONE HTTPS://GITHUB.COM/VINCENTWEI1021/VIDEO-SHOTCRAFT.GIT CD VIDEO-SHOTCRAFT # CLAUDE CODE LN-S"$(PWD)"~/.CLAUDE/SKILLS/VIDEO-SHOTCRAFT WD)"~/.CODEX/SKILLS/VIDEO-SHOTCRAFT IN-S "$(PWD)"" # CODEX 国内访问GIHUB 假的语,可以从ATOMSIT.CONE HTTPS;/ATONE HTT.CONE HTT.CONE HTT.CONE HTT.CONE HTT.CONIVIDED-SHOTCRAR -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795757335773-7a40d783-4dce-49ae-a724-959e65d17750.png)

<!-- 这是一张图片，ocr 内容为：镜头库 124张配方卡,分10类,共150个镜头.可以在GALLERY里搜索,复制卡名. 运镜与空间13个 开场与品牌11个 VIDEE-SHOTCRAFT COMMANDBAR ADD A STHOT IN-ONE LINE SCALE LIVE METRICS ASSISTANT DRAFTS SHETS YOU SPPROVE AZ INSIGHTS FROM ONE PROMPT TO A FINISHED LAUNCH FILM. RANDERS , TIMING AND PECE NAVIGATION ELVERY SHOT,ONE CLICK ANMY TEXT-AS-MASK:产品从标题字里透出来 EXPLODED-VIEW:页面倾斜,构件拆开 转场19个 文字与字卡25个 COLOR SPRINGS GRAIN TYPOGRAPHY CINEMATIC REMOTION FRAME MOTION.CRAFT THE SHOT. MOTION BIUR CANM LAYERS BEAT GRID LIGHTING CARD-FLOCK-TUMBLE:卡片群翻滚成标题 文字隧道收成品牌短句 FLYING-WORDS: -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795757347020-5557a04c-1008-400b-97f2-cf9ddb7d7803.png)

