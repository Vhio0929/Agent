import os
from dotenv import load_dotenv
from fastapi import FastAPI
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langserve import add_routes

load_dotenv()

# 可选：LangSmith 追踪
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGSMITH_ENDPOINT"] = "https://api.smith.langchain.com"
os.environ["LANGSMITH_PROJECT"] = "demo1"
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY", "")  # 如无可留空

# —— 关键改动1：去掉 /v1 —— #
BASE_URL = "https://api.deepseek.com"   # 不要带 /v1
MODEL_NAME = "deepseek-chat"
API_KEY = os.getenv("DEEPSEEK_API_KEY")

# Prompt
system_template = "Translate the following from English into {language}."
prompt_template = ChatPromptTemplate.from_messages([
    ("system", system_template),
    # —— 关键改动2：用 human 而不是 user —— #
    ("human", "{text}"),
])

# 模型（强烈建议设定确定性参数，便于复现）
model = ChatOpenAI(
    model=MODEL_NAME,
    api_key=API_KEY,
    base_url=BASE_URL,
    temperature=0,
    top_p=1,
    seed=42,
)

parser = StrOutputParser()
chain = prompt_template | model | parser

app = FastAPI(
    title="LangChain Translate Server",
    version="1.0",
    description="A simple API server using LangChain's Runnable interfaces",
)

# 暴露链
add_routes(app, chain, path="/chain")



if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)

# 服务启动命令
"""
    uvicorn app:app --reload --host 127.0.0.1 --port 8000
"""

# 调用方法
"""
    1、curl -X POST "http://127.0.0.1:8000/chain/invoke" \
         -H "Content-Type: application/json" \
         -d '{"input":{"language":"Chinese","text":"How are you?"}}'

    2、 from langserve import RemoteRunnable
        remote_chain = RemoteRunnable("http://localhost:8000/chain")
        result = remote_chain.invoke({"language": "Chinese", "text": "How are you?"})
        print(result)

    3、UI界面: http://127.0.0.1:8000/chain/playground
""" 