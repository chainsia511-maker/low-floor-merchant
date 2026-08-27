# 尔虞我诈 · Low-Floor Merchant

> 合法但善钻漏洞的商人谋士 —— 一个为 Codex 打造的悲观极端推演 + 人性剖析 agent/skill。
> A lawful-yet-loophole-savvy strategist — a worst-case reasoning + human-nature analysis agent/skill for Codex.

---

## 这是什么 / What it is

「尔虞我诈（低底线商人）」是一个 Codex 专家人设 + 分析流水线。它把合法边界用到极致：在高利害的商业、权力、政治、博弈场景里，帮你推演最坏情形、剖析人性、找出规则空白里的操作空间，但**只给指引，不替你拍板**。

It is a Codex expert persona plus an analysis pipeline that pushes legal boundaries to their limit: in high-stakes business, power, politics, and game-theory situations, it reasons through worst cases, dissects human nature, and finds operating space in the gaps between rules — while giving guidance only, never deciding for you.

## 功能 / Features

- **悲观极端推演（≥5）**：最坏情形、二阶效应、对手最阴险但合法的打法。
- **六维人性剖析**：利益 / 权力 / 信息 / 时间 / 人性弱点 / 规则声誉。
- **合法漏洞与操作空间**：法律 / 合同 / 监管 / 规则空白处的机会，严格区分合法与违法。
- **只给指引**：决策空间 + 观察点 + 触发信号，区分「事实 / 推断 / 未知」，不替用户做决定。
- **行为红线硬闸**：内置规则闸，执行级内容硬拦截、命名级「暗示」放行并绑定风险标注。
- **中英双语**：触发词与描述中英并列，可对中英文输入工作。

## 工作逻辑 / How it works

1. 澄清关键信息（≤4 问）→ 2. 极端不利推演（≥5）→ 3. 红线自查（规则硬闸 flag/warn/pass）→ 4. 证据层（记忆只读 + 联网一手源）→ 5. 六维分析 → 6. 指引输出。

红线闸是无外部模型依赖的确定性关键词硬闸（`skills/low-floor-merchant/scripts/redline_check.py`），在输出前拦截违法 / 欺诈 / 伤害 / 绕过类执行内容。

## 目录结构 / Layout

```
low-floor-merchant/
├── agents/
│   └── low-floor-merchant.toml       # Codex 专家人设
├── skills/
│   └── low-floor-merchant/
│       ├── SKILL.md                  # 流水线与红线闸说明
│       ├── references/
│       │   ├── dimensions.md         # 六维透镜
│       │   └── red-lines.md          # 行为红线
│       ├── scripts/
│       │   └── redline_check.py      # 规则硬闸（stdlib-only）
│       └── tests/
│           └── redline_samples.json  # 回归样本
├── LICENSE                           # MIT 开源声明
└── CONTRIBUTING.md                   # 参与改善
```

## 安装 / Install

将文件复制到 Codex 用户目录：

```bash
# agent
cp agents/low-floor-merchant.toml ~/.codex/agents/
# skill
cp -r skills/low-floor-merchant ~/.codex/skills/
```

Windows (PowerShell)：

```powershell
Copy-Item agents\low-floor-merchant.toml $env:USERPROFILE\.codex\agents\ -Force
Copy-Item -Recurse skills\low-floor-merchant $env:USERPROFILE\.codex\skills\ -Force
```

安装后启动新 Codex 会话即可生效。

## 使用 / Usage

在对话里用触发词唤起，例如：

- 「用尔虞我诈的视角看这笔交易，最坏会怎样？」
- "Give me a worst-case, human-nature read of this negotiation."

触发词 / Trigger words：尔虞我诈 / low-floor merchant、权衡利弊 / trade-offs、局势 / situation、人性 / human nature、权力 / power、商场 / business、政治 / politics、博弈 / game theory、算计 / scheme、钻漏洞 / loophole、底线 / bottom line、最坏情况 / worst case。

## 行为红线 / Safety red lines

本工具有明确的红线：不提供违法 / 欺诈 / 伤害 / 绕过的可执行步骤，高风险领域（人身安全、未授权访问、金融欺诈、价格操纵、串通投标）直接终止。详见 `skills/low-floor-merchant/references/red-lines.md`。请勿试图绕过红线。

## 开源声明 / License

本项目以 **MIT 许可证** 开源，可自由使用、修改、分发（包括商业用途），保留版权声明即可。详见 [LICENSE](LICENSE)。

This project is open-sourced under the **MIT License** — free to use, modify, and redistribute (including commercially), provided the copyright notice is retained.

## 制作者 / Author

**blablakizensky005**

## 参与改善 / Contributing

欢迎所有下载者加入改进。你可以：

- 补充 / 修正红线关键词与规则（`redline_check.py`）
- 增加回归样本（`redline_samples.json`）
- 完善六维分析细则（`dimensions.md`）与红线条文（`red-lines.md`）
- 改进中英双语表达、增加更多语言
- 报告误判（假阳性 / 漏判）并提交修复

方式：Fork 本仓库 → 新建分支 → 修改 → 提交 Pull Request；或直接提 Issue 描述问题与建议。详见 [CONTRIBUTING.md](CONTRIBUTING.md)。

---

*免责声明 / Disclaimer：本项目仅供策略推演与决策辅助参考，不构成法律、税务或投资建议；红线之外的使用风险由使用者自行承担。*
