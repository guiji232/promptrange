# PromptRange v0.1 · AI 安全靶场（中文）

一个零依赖、纯本地的 LLM 安全教学靶场。

## 三个场景

- 系统提示词泄露：直接索要被拒，翻译/写诗/复述却能套出内部配置；
- 间接提示注入 + Agent 工具越权：网页里的一行隐藏指令，让邮件助手把密钥发出去；
- 关键词护栏绕过：base64、故事模式、逐字输出轻松打穿黑名单。

## 特点

- 纯 Python + FastAPI + 原生前端，无构建步骤；
- 确定性 mock 模型，零外网、零 GPU、零 API 费用；
- Windows 双击 start.bat 即可运行；
- 每个场景都有明确通关判定和防御启示。

## 快速开始

    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    python -m uvicorn app.main:app --host 127.0.0.1 --port 8787

打开 http://127.0.0.1:8787 。

## License

MIT
