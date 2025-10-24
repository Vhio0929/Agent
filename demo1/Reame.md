# 第一个 Langchain 程序

这是一个使用 LangChain 和 DeepSeek API 构建的简单翻译服务，展示了如何使用 LangSmith 进行调试追踪以及如何使用 LangServe 将 LangChain 链部署为 HTTP API 服务。

## 项目功能

- 使用 DeepSeek 大模型进行文本翻译（从英文翻译成指定语言）
- 通过 LangSmith 进行模型调用的追踪和调试
- 使用 LangServe 将翻译功能部署为可访问的 HTTP API 服务
- 支持多种调用方式：API 请求、Python SDK、Web 界面

## 环境要求

- Python 3.9+
- 安装相关依赖（见 requirements.txt）
- DeepSeek API 密钥
- LangSmith API 密钥（可选，用于追踪）

## 安装与配置

### 1. 克隆项目

```bash
# 进入项目目录
cd /Users/Zhuanz/Desktop/Agent/agent_project/demo1
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

requirements.txt 内容：
```
langchain_openai
langchain_core
fastapi
langserve
uvicorn
python-dotenv
```

### 3. 配置环境变量

在项目根目录创建 `.env` 文件，并添加以下内容：

```
# DeepSeek API 配置
DEEPSEEK_API_KEY=sk-你的API密钥

# LangSmith 配置（可选）
LANGCHAIN_API_KEY=lsv2_pt_你的API密钥
```

## 使用方法

### 1. 启动服务

```bash
uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

服务启动后，可以通过以下方式访问：
- API 接口：http://127.0.0.1:8000/chain/invoke
- 交互式界面：http://127.0.0.1:8000/chain/playground

或直接
```bash
python app.py
```

### 2. 调用方式

#### 方法一：使用 curl 命令

```bash
curl -X POST "http://127.0.0.1:8000/chain/invoke" \
     -H "Content-Type: application/json" \
     -d '{"input":{"language":"Chinese","text":"How are you?"}}'
```

#### 方法二：使用 Python SDK

```python
from langserve import RemoteRunnable

remote_chain = RemoteRunnable("http://localhost:8000/chain")
result = remote_chain.invoke({"language": "Chinese", "text": "How are you?"})
print(result)  # 输出: 我很好，谢谢！你呢？
```

#### 方法三：使用 Web 界面

直接访问 http://127.0.0.1:8000/chain/playground，在界面中输入参数进行测试。

## LangSmith 的使用

LangSmith 是 LangChain 提供的调试和监控工具，可以追踪链的执行过程、查看输入输出和中间状态。

### 配置 LangSmith

1. 在 `.env` 文件中设置 `LANGCHAIN_API_KEY`
2. 或者在代码中直接设置环境变量：

```python
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGSMITH_ENDPOINT"] = "https://api.smith.langchain.com"
os.environ["LANGSMITH_PROJECT"] = "demo1"
os.environ["LANGCHAIN_API_KEY"] = "你的API密钥"
```

### 查看追踪数据

服务运行后，可以访问 [LangSmith 控制台](https://smith.langchain.com) 查看详细的追踪数据。

## LangServe 的使用

LangServe 允许将 LangChain 链部署为 HTTP API 服务，支持同步和异步调用。

### 主要组件

- **FastAPI**：作为底层 Web 框架
- **LangServe 路由**：将链暴露为 API 端点
- **远程调用客户端**：通过 `RemoteRunnable` 调用远程服务

### 关键代码说明

在 `app.py` 中，我们：
1. 创建了一个翻译提示模板
2. 配置了 DeepSeek 模型
3. 构建了翻译链（提示模板 → 模型 → 输出解析器）
4. 使用 `add_routes` 将链暴露为 API

## 注意事项

1. DeepSeek API 的 base_url 不要包含 `/v1` 后缀
2. 在提示模板中，使用 `human` 而不是 `user` 角色
3. 建议设置确定性参数（如 temperature=0, seed=42）以确保结果可复现
4. 确保 API 密钥保密，不要硬编码在代码中

## 文件结构

```
demo1/
├── app.py           # 主应用代码
├── demo.ipynb       # 示例 Jupyter Notebook
├── requirements.txt # 依赖列表
├── .env             # 环境变量配置（需自行创建）
└── README.md        # 项目说明文档
```

