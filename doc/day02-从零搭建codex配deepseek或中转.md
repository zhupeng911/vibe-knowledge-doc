> <font style="color:rgb(25, 27, 31);">不管是谁，先安装cc-switch，因为后续需要不断的改配置文件，新手小白可能连配置文件的地址都找不到，CC-Switch 的核心作用，是把原本分散在各个 AI 编程/Agent 工具本地目录和不同配置文件里的供应商、能力扩展、提示词、会话与用量数据，收拢到一个统一的本地管理控制台中集中治理与快速切换。</font>
>
> <font style="color:rgb(25, 27, 31);">PS：下述软件，包括win、mac版本，我已分享至百度网盘，不再赘述</font>
>

# <font style="color:rgb(25, 27, 31);">cc-switch</font>
下载地址：

[CC Switch 官方网站 - AI 编程工具统一管理平台](https://ccswitch.io/zh/)



<!-- 这是一张图片，ocr 内容为：首页文档攻略更新日志 免费下载 站长接入 CC SWITCH 赞助商 下载MACOS版41.3MB APPLESILICON与INTEL通用 也可以通过HOMEBREW安装: BREW INSTALL--CASK CC-SWITCH 不是你的设备?在下方选择其他平台. 全部平台 WINDOWS LINUX MACOS 安装镜像(.DMG) 推荐 UNIVERSAL 41.3 MB 双击安装即可使用 SHA-256 UNIVERSAL C4C080CEB7..3F69BE 压缩包(.ZIP) UNIVERSAL41.41.4 MB 免安装,解压即用 UNIVERSAL 402A03E158..74F7D6 SHA-256 MACOS 安装包已通过 APPLE代码签名与公证 校验完整性:下载后在终磁执行 SHASUM -A 256 <FILE),输出应与此处及GTHUB RELEASES 页面显示的SES 页面显示的SHA-256一致. -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795745418445-5e151e9d-4c70-466e-892e-3da574670ae1.png)



无脑安装下一步

<!-- 这是一张图片，ocr 内容为：CC SWITCH SETUP WELCOME TO THE CC SWITCH SETUP WIZARD THE SETUP WIZARD WILL INSTALL CC SWITCH ON YOUR COMPUTER. CLICK NEXT TO CONTINUE OR CANCEL TO EXIT THE SETUP WIZARD. CANCEL NEXT BACK -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795745625923-7da6b718-957b-45e9-8345-874e9bf193e4.png)

<!-- 这是一张图片，ocr 内容为：CC SWITCH +添加供应商 直连?DEFAULT CLAUDE CODE CLAUDE CODE 聚合 G路由 直连 CLAUDE DESKTOP CODEX CLAUDEOFFICIAL(官方) GEMINI CLI HTTPS://WWW.ANTHROPIC.COM/CLAUDE-CODE GROK BUILD OPENCODE DEFAULT D 使用中 HTTPS://OPEN.BIGMODEL.CN/API/ANTHROPIC OPENCLAW HERMES PI MINIMAX CODE KIMI CODE DEEPSEEK HARNESS MCP SKILLS 插件 提示词 会话 授权中心 山用量统计 字设置 品应用 -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795745668487-ba6ab93a-b92c-497c-a026-a5178c5ee7ac.png)

# codex
下载地址：

[Codex | OpenAI 打造的 AI 编码助手](https://openai.com/zh-Hans-CN/codex/)

<!-- 这是一张图片，ocr 内容为：MICROSOFT STORE CHATGPT OPENAI 正在下载...(1%) 已下载7.6 MB(共734.0 MB) 取消 -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795746025894-0282020e-228c-447a-8b1a-7d509ed2831f.png)

等待下载完成....



安装完成，先不要登录，因为咱也没有账号，下面就要去deepseek或者第三方中转站申请API key

<!-- 这是一张图片，ocr 内容为：SIGN IN TO CHATGPT CONTINUE TO SIGN IN SIGN IN ANOTHER WAY SIGN UP -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795746282152-5eff82bb-d193-4160-b439-df8d559105fb.png)



mac版本安装大差不多，或者可以根据brew安装也行



暂停休息十分钟....



# 接deepseek
官网：

[DeepSeek Platform](https://platform.deepseek.com/)



创建APIKey，务必要复制保存下来，后面就无法保存了，除非你重新创建

<!-- 这是一张图片，ocr 内容为：DEEPSEEK 开放平台 API KEYS 列表内是你的全部APKEY,APIKEY仅在创建时可见可复制,请变等保存.不要与他人共享你的APLKEY,或将其暴露在测观其他善户消代码中. L 用量信息 为丁保护核的账户安全.我们可能会自动采用我行发现已公开进商的AB1KOY,我们未对2026年4月25日前创理的APLKBY的使用情况进行部后 单个账号最多可以保留300个API KEY. API KEYS 创建APIKEY 按API KEY 查看用量 充值 账单 创建日期 名称 最新使用日期 TRACKING ID KEY SK-8F4E0****78E3 2026-11-24 2026-04-29 425842F9-F0A....A94174D83C04 DEV -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795746570341-6da2fb8d-a220-417e-8fd3-5f49b261c4d8.png)

<!-- 这是一张图片，ocr 内容为：创建API KEY 2026-11-27 请将此APIKEY保存在安全且易于访问的地方.出于 安全原因,你将无法通过APIKEYS管理界面再次查看 2026-04-29 它.如果你丢失了这个KEY,将需要重新创建. 复制 SK-ADF40F11818049309AB29D33602 提示:不要与他人共享你的 API KEY,或将其暴露在 浏览器或其他客户端代码中. -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795746633723-f8ec0ffd-985e-4293-a7d8-11b421fa5143.png)



后面关键一步：在cc-switch配置deepseek

+ 添加供应商，左侧选择codex，不能选错

<!-- 这是一张图片，ocr 内容为：CC SWITCH 添加供应商 直连?未选择 CODEX CLAUDE CODE &路由 直连 W CLOUDE DERKTOP CODEX )(官方 OPENAL OFFICIAL GEMINI CLT 账号会随CODEXCLI当前登录变化 GROK BUILD OPENCODE OPENCLAW HERMES PI 咖 MINIMAX CODE K KIMI CODE DEEPSEEK HARNESS MCP SKILLS 插件 中提示词 会话 -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795746786902-e83078c7-cc8d-4400-a67d-b73f15460ebc.png)

<!-- 这是一张图片，ocr 内容为：CC SWITCH 添加供应商 CODEX CLAUDE CODE 搜索名称或网址,例如 KIMI,智谱,OPENROUTER CLAUDE DESKTOP CODEX 全部 自定义配置 112 GEMINI CLI 手动填与请求地址和APIKEY 账号登录 3 CGROK BUILD 账号登录 模型厂商 19 OPENCODE OPENAL OFFICIAL GITHUB COPILOT OPENCLAW 第三方平台 81 需要路由 用CHATGPT账号登录 用GITHUB账号登录 HERMES 云服务商 5 PI XAI(GROK) OAUTH XI 需要路由 本地 4 用XAL账号登录 MINIMAX CODE KIMI CODE 跨应用 模型厂商 DEEPSEEK HARNESS 统一供应商 2 BAIDU QIANFAN ASTRON CODING PLAN W CLOUD.BAIDU.COM.3个版本 MAAS.XFYUN.CN 园品 MCP BYTEPLUS BAILING 需要路由 SKILLS DEVELOPER.ANT-LING.COM BYTEPLUS.COM 插件 火山引擎 DEEPSEEK 提示词 VOLCENGINE.COM.3个版本 PLATFORM.DEEPSEEK.COM 会话 Q KIMI 授权中心 LONGCAT PLATFORM.KIMI.COM.4个版本 LONGCAT.CHAT 山 用量统计 MINIMAX META MODEL API SISS 8 品应用 应设置 -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795746810953-ee2a5449-3d40-4fab-844e-c4cace2330a2.png)



<!-- 这是一张图片，ocr 内容为：添加供应商 CC SWITCH CODEX CLAUDE CODE CLAUDE DESKTOP DEEPSEEK 8 更换 PLATFORM.DEEPSEEK.COM CODEX GEMINI CLI 备注 名称 GROK BUILD 例如:公司专用账号 DEEPSEEK OPENCODE OPENCLAW 官网链接 HERMES HTTPS://PLATFORM.DEEPSEEK.COM PI MINIMAX CODE 复制 API KEY 获取APIKEY KIMI CODE DEEPSEEK HARNESS ANTIGRAVITY API请求地址* 管理与测速 OH MY PI HTTPS://API.DEEPSEEK.COM COPILOT CLI WORKBUDDY 模型列表 选择模型 手动添加 CODEBUDDY 修改后需要重启CODEX. 思考等级 菜单显示名 上下文窗口 实际请求模型 中农园日 MCP DEEPSEEK V4.1 FLASH SKILLS LOW,HIGH,MAX DEEPSEEK-FLASH 1048576 插件 @ DEEPSEEK-V4-PRO DEEPSEEK-V4-PRO LOWMEDIUM,MAX 1048576 提示词 会话 子代理模型 授权中心 留空则跟随主模型 默认强度 山用量统计 -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795747254949-6f282f04-cd47-4227-9af8-743fb640dffc.png)



codex再次登录：

<!-- 这是一张图片，ocr 内容为：SIGN IN TO CHATGPT CONTINUE TO SIGN IN SIGN IN ANOTHER WAY SIGNUP -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795747330335-175b2556-ed57-4cf7-9346-598000345d05.png)

登录过程，会再次添加一次API key，最终登录成功，发个问题验证一下，我不用deepseek就不测了，下一步接入中转我再测试

<!-- 这是一张图片，ocr 内容为：EDIT HELP VIEW FILE CODEX NEW CHAT SCHEDULED PLUGINS PROJECTS NO PROJECTS RECENTS NO CHATS WHAT SHOULD WE BUILD? THIS COMPUTER CHOOSE PROJECT DO ANYTHING DEEPSEEK V4.1 FLASH HIGH ASK FOR APPROVAL DEEPSEEK -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795747400959-bbbbcced-a933-411f-b3c5-c462be43e3f5.png)



# 接第三方API中转
中转渠道各式各样，不做推荐，也可以接入火山引擎、阿里百炼、百度云各类国产厂商都可以，接入步骤都差不多，各自的平台也都有接入手册。



以我常用的一家中转为例：【暂不提供】



同样先创建API key：

<!-- 这是一张图片，ocr 内容为：API KEYS OO 个人账户 管理网关密钥,用一个账户访问GPT,CLAUDE,GROK 和 GEMINI. 品概览 密钥管理 创建APIKEY 1个APIKEY,归属于个人账户 APIKEYS 山统计 CLAUDE 由你 21小时前 预算上限不限 已启用 永久有效 创建APIKEY SK-HAOAI*'''KKVK 请求明细 创建API KAY 以调用网关, 钱包 名称 笛推荐 例如 PRODUCTION KEY 每账户设置 有效期 永不过期 渠道 默认渠道 自动模式使用平台裁认渠道;也可选择公开渠道或已明确授权给当前张户或 团队的私有渠道. 取消 创建 -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795747716011-036fdda6-4cd9-4fba-a49d-6ac8a41ce477.png)



官方文档：

配置cc-switch，务必选择gpt相关模型，claude模型在codex不能用，因为两家协议不一致

<!-- 这是一张图片，ocr 内容为：CC SWITCH 添加供应商 CODEX CLAUDE CODE 可选) HTTPS://EXAMPLE.COM CLAUDE DESKTOP CODEX 口复制 API KEY GEMINI CLI 选择模型 GROK BUILD 勾选的模型会加入列表,取消勾选会从列表中移除. OPENCODE API  请求地 管理与测速 全不选 全选 搜索模型... OPENCLAW HTTPS://API 只看已选 已选3/共27 HERMES 272K  图片 GPT-5.6-SOL 模型列表 OPENAI +手动添加 烂选择模型 MINIMAX CODE 修改后需要重 272K推理图片 GPT-5.6-TERRA OPENAI KIMI CODE 272K推理图片 GPT-6-ASTRA 默认模型 OPENAI DEEPSEEK HARNESS ANTIGRAVITY GPT-5.6-SO 272K  图片 GPT-6-LUNA OPENAI OH MY PI 272K 推理图片 GPT-6-SOL OPENAI 子代理模型 COPILOT CLI 272K 推理图片 GPT-6.1-SOL OPENAI 默认强度 WORKBUDDY 留空则跟防 CODEBUDDY 272K 推理图片 GPT-6.1-TERRA OPENAI 子代理并发 272K 推理图片 GPT-6.2-ASTRA OPENAI 留空则用 MCP 272K推理图片 GPT-6.2-SOL OPENAI SKILLS 自动审批模 插件 应用 取消 CODEX  默诊 提示词 会话 授权中心 -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795748040544-af5d584c-3928-457b-8524-fba7b26982ff.png)



最终配置：

<!-- 这是一张图片，ocr 内容为：CC SWITCH 添加供应商 CODEX CLAUDE CODE CLAUDE DESKTOP 更换 自定义配置?手动填写所有字段 CODEX GEMINI CLI 备注 名称 C GROK BUILD 例如:公司专用账号 H OPENCODE OPENCLAW 官网链接 HERMES HTTPS://EXAMPLE.COM(可选) PI MINIMAX CODE API KEY K' KIMI CODE DEEPSEEK HARNESS ANTIGRAVITY 今管理与测 API请求地址*R OH MY PI COPILOT CLI WORKBUDDY +手动添加 烂选择模型 模型列表 CODEBUDDY 修改后需要重启CODEX. 思考等级 实际请求模型 上下文窗口 MCP 回家 272000 NONE.LOW+MAX GPT-5.6-SOL GPT-5.6-SOL SKILLS 插件 LOW-MAX 272000 GPT-6-ASTRA GPT-6-ASTRA 中提示词 272000 APT-6-LUNA GPT-6-LUNA NONELOW+MAX 会话 P授权中心 272000 NONE,LOW-MAX GPT-6-SOL GPT-6-SOL 山用量统计 -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1796002614318-dd426cdf-71f9-4bc8-a5ff-312d4cd2cfb3.png)



切换到第三方API中转的配置：

<!-- 这是一张图片，ocr 内容为：CC SWITCH 添加供应商 CODEX 直连.HAO-AI CLAUDE CODE 罗路由 聚合 直连 CLAUDE DESKTOP CODEX 切换前就开着的CODEX可能还在用之前的账号或模型列表 GEMINI CLI 真面版:要彻底退出再重开(MACOS 上按SEQ,只关窗口不行):编辑器插件要重开缩辑器窗口. CCSWITCH看不到桌面版和编辑器播件是否在运行:没开着的话直接关掉这条提示即可. GROK BUILD OPENCODE OPENALOFFICIAL官方 OPENCLAW 账号会随CODEXCLI当前登录变化 HERMES PI DEEPSEEK MINIMAX CODE HTTPS://PLATFORM.DEEPSEEK.COM KIMI CODE DEEPSEEK HARNESS 使用中 ANTIGRAVITY OH MY PI COPILOT CLI WORKBUDDY CODEBUDDY -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1796002630971-9dc13dd2-4f8e-4fa7-9438-9f4ab7efa843.png)



重启codex，问个简单问题，回答成功

<!-- 这是一张图片，ocr 内容为：你是谁 我是CODEX,一个能与你共同处理软件开发,代码分析和技术问题的AL助手.也可以帮你查资料,整理内容或完成其他. 日常任务. 哪个模型 WORKED FOR 42秒 .CODEX 里可选模型会因账号,工作区和设置而不同. 当前这段对话使用的是GPT-5系列的 CODEX 编程代理.CO (HELP.OPENAI.COM) WORK WITH CODEX ASK FOR APPROVAL 5.6 SOL HIGH -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795748295485-929f0f51-409d-4e69-b909-593e10236c4d.png)



**<font style="color:#DF2A3F;">MAC更简单，跟上面操作一样</font>**



同志，你再进一步！

