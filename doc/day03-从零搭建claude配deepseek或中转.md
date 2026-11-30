> 有了前面的铺垫，我们已经具备本地环境开发、cc-switch模型转换的能力，已经可以通过codex进行vibe创作，但是由于大模型能力的限制，你会逐渐发现无论是deepseek、还是gpt总是无法满足你生成高质量视频的需求。
>
> 因此你就想着再进一步，走到claude的怀抱，充分享受claude-opus-5.5、claude-fable-5.2给你带来的巨大震撼，即将迈入最终章。
>
> 但是claude桌面版必须要登录，由于政策原因，我们无法使用，只能借助claude-code命令行终端+第三发API中转也可以使用最新的claude模型，需要科学上网
>

# claude-code
官网：

[Quickstart - Claude Code Docs](https://code.claude.com/docs/en/quickstart#step-1-install-claude-code)



windows安装：

+ 方式一：如果失败，就换方式二

```java
irm https://claude.ai/install.ps1 | iex
```



+ 方式二：

```java
curl -fsSL https://claude.ai/install.cmd -o install.cmd && install.cmd && del install.cmd
```



mac安装：

```java
brew install --cask claude-code
```



验证：

<!-- 这是一张图片，ocr 内容为：PS C:\WINDOWS\SYSTEM32\WINDOWSPOWERSHELL\VL.0> CLAUDE --VERSION 2.1.87 (C1AUDE CODE) PS C:\WINDOWS\SYSTEM32\WINDOWSPOWERSHELL\V1.0> -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795749687158-4ad74145-3d61-484c-827b-c731a48ed876.png)



创建一个测试项目

cd /path/to/your/project

claude

<!-- 这是一张图片，ocr 内容为：PS D:\ZHUPENG\IDEA\JAVA-CODE> PWD PATH D:\ZHUPENG\IDEA\JAVA-CODE PS D:\ZHUPENG\IDEA\JAVA-CODE> CLAUDE CLAUDE CODE V2.1.87  GLM-4.5-AIR - API USAGE BILLING II  D:\ZHUPENG\IDEA\JAVA-CODE INSTALL THE PYCHARM PLUGIN FROM THE JETBRAINS HARKETPLACE; HTTPS://DOCS.OLAUDE.COM/S/CLAUDE-COD -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795749954551-80e43c0f-3c6c-44f5-86ad-c844744b6512.png)



# 接deepseek
先申请APIkey，见codex

在cc-switch接入

<!-- 这是一张图片，ocr 内容为：CC SWITCH 添加供应商 CLAUDE CODE CLAUDE CODE HTTPS://PLATFORM.DEEPSEEK.COM CLAUDE DESKTOP CODEX 口复制获取APIKE API KEY GEMINI CLI GROK BUILD OPENCODE 请求地址*R 夕管理与测 OPENCLAW HTTPS://API.DEEPSEEK.COM/ANTHROPIC HERMES PI ALON MINIMAX CODE 高级选项 K' KIMI CODE 上游格式 DEEPSEEK HARNESS ANTHROPIC MESSAGES (原生) ANTIGRAVITY OH MY PI 完整URL COPILOT CLI 认证字段 WORKBUDDY ANTHROPIC.AUTH.TOKEN(默认) CODEBUDDY 次一键设置 模型映射 山获取模型列表 敬回即 MCP SKILLS 显示名称 实际请求模型 声明支持1M 模型角色 插件 DEEPSEEK-FLASH 1M DEEPSEEK-FLASH SONNET 中提示词 G 会话 1M DEEPSEEK-FLA DEEPSEEK-FLASH OPUS 授权中心 DEEPSEEK-FLASH 1M DEEPSEEK-FLA FABLE 山用量统计 今日S0.21 添 取消 品应用 空设置 -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795749845905-ca03c4f9-bc68-4000-a114-14792e102255.png)



验证：在终端进入你创建的项目，执行命令 claude后，通过/model选择你需要的模型

<!-- 这是一张图片，ocr 内容为：D:\ZHUPENG\IDEA\JAVA-CODE D:\ZHUPENG\IDEA\JAVA-CODE INSTALL THE PYCHARM PLUGIN FROM THE JETBRAINS HANKETPLACE; HTTPS://DOCS.CTAUDE.COM/S/CLAUDE-CODE-COD /MODEL SELECT MODEL SWITCH BETWEEN CLAUDE MODELS. APPLIES TO THIS SESSION AND FUTURE CLAUDE CODE SESSIONS. FOR OTHER/ERE USE THE DEFAULT MODEL (CURRENTLY QLM-4.5-AIR) - $3/$15 PER NTOK- DEFAULT (RECOMMENDED) NG SESSIONS - $3/$15 PER MTOK  SONNET 4.6 FOR LONG S (1M CONTEXT) SONNET 3. OPUS (1M CONTEXT) ST CAPABLE FOR COMPLEX WORK MOST CAP OPUS 4.6 WITH 1M CONTEXT  FASTEST FOR QUICK A $1/$5 PER MTOK 4. HAIKU HAIKU 4.5 ANSWERS (DEFAULT) MEDIUM EFFORT ￥ TO ADJUST -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795750018912-615b4f12-d016-4b77-a9f1-92dcc1fdf63b.png)



# 接第三方API中转
同样先创建API key：

<!-- 这是一张图片，ocr 内容为：API KEYS OO 个人账户 管理网关密钥,用一个账户访问GPT,CLAUDE,GROK 和 GEMINI. 品概览 密钥管理 创建APIKEY 1个APIKEY,归属于个人账户 APIKEYS 山统计 CLAUDE 由你 21小时前 预算上限不限 已启用 永久有效 创建APIKEY SK-HAOAI*'''KKVK 请求明细 创建API KAY 以调用网关, 钱包 名称 笛推荐 例如 PRODUCTION KEY 每账户设置 有效期 永不过期 渠道 默认渠道 自动模式使用平台裁认渠道;也可选择公开渠道或已明确授权给当前张户或 团队的私有渠道. 取消 创建 -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795747716011-036fdda6-4cd9-4fba-a49d-6ac8a41ce477.png)



配置cc-switch，务必选择claude模型

<!-- 这是一张图片，ocr 内容为：编辑供应商 API格式 ANTHROPIC MESSAGES (原生) 选择供应商API的输入格式 认证字段 ANTHROPIC AUTH_TOKEN (默认) 选择写入配置的认证环境变量名 次一键设置 获取模型列表 模型映射 如果供应商原生提供CLAUDE系列模型,通常无需配置.仅在需要将请求映射到不同模型名称时填写. HAIKU默认模型 主模型 ANTHROPIC/CLAUDE-HAIKU-5-5 ANTHROPIC/CLAUDE-OPUS-5-5 OPUS 默认模型 SONNET默认模型 ANTHROPIC/CLAUDE-FABLE-5-2 ANTHROPIC/CLAUDE-HAIKU-5-5 写入通用配置 配置JSON 保存 -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795750136677-013f8938-043c-4ff5-a69b-a812374f6981.png)



验证下：

<!-- 这是一张图片，ocr 内容为：CLAUDE CODE V2.1.304  OPUS 5.5 - API USAGE BILLING ~/IDEAPROJECTS/ADVANCED-JAVA SELECT MODEL R OTHER/PREVIOUS MO UR PICK BECOMES THE DEFAULT FOR NEW SESSIONS. FOR OTHE SWITCH BETWEEN CLAUDE MODELS.YOUR F CUSTOM SONNET MODEL (ANTHROPIC/CLAUDE-HAIKU-5-5) 4.HAIKU 5.5 5. HAIKU  5 CUSTOM HAIKU MODEL (ANTHROPIC/CLAUDE-HAIKU-5-5) 6. OPUS 5.5 BEST FOR EVERYDAY, COMPLEX TASKS (ANTHROPIC/CLAUDE-OPUS-5-5) -->
![](https://cdn.nlark.com/yuque/0/2026/png/26153489/1795750185909-18240c44-091d-4f7d-bf23-f39c743796e7.png)



配置成功，快乐的进行vibe coding

🎉🎉🎉

