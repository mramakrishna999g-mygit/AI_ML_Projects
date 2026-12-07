# If needed on a fresh VM/Colab:
# !pip -q install "langchain>=0.3,<0.4" "langchain-core>=0.3,<0.4" "langchain-openai>=0.2,<0.3" "langchain-community>=0.3,<0.4" "langgraph>=0.2,<0.3" "faiss-cpu" "python-dotenv" "tiktoken"

import os, time, json
from typing import Literal

from dotenv import load_dotenv, find_dotenv
_ = load_dotenv(find_dotenv())

from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

from pydantic import BaseModel, Field, conint  # FIXED: pydantic v2 (was langchain_core.pydantic_v1)
from langchain_core.tools import tool
from langchain_core.prompts import ChatPromptTemplate
from langchain.agents import create_tool_calling_agent, AgentExecutor

import os

openai_api_key = os.getenv("OPENAI_API_KEY")
openai_base_url = os.getenv("OPENAI_BASE_URL")

if openai_api_key is None:
    print("⛔️ no OPENAI_API_KEY")
else:
    print("✅ OPENAI_API_KEY initialized")

if openai_base_url is None:
    print("⛔️ no OPENAI_BASE_URL")
else:
    print("✅ OPENAI_BASE_URL initialized")


# ---------- clients ----------
LLM = ChatOpenAI(
    model_name="gpt-4o-mini",
    #api_key="voc-95275017016514746843066a927cf479be52.52071862",
    #base_url=os.getenv("OPENAI_BASE_URL", "https://openai.vocareum.com/v1"),

    api_key = openai_api_key,
    base_url = openai_base_url,
    temperature=0,
)

EMB = OpenAIEmbeddings(
    #api_key="voc-95275017016514746843066a927cf479be52.52071862",
    #base_url=os.getenv("OPENAI_BASE_URL", "https://openai.vocareum.com/v1"),
    api_key = openai_api_key,
    base_url = openai_base_url,
    model="text-embedding-3-small",
)
