import os
import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

# 配置 LangSmith 追踪功能
os.environ["LANGCHAIN_TRACING_V2"] = os.environ.get("LANGCHAIN_TRACING", "true")
os.environ["LANGCHAIN_API_KEY"] = os.environ.get("LANGCHAIN_API_KEY", "")
os.environ["LANGCHAIN_PROJECT"] = os.environ.get("LANGCHAIN_PROJECT", "default")

# 设置 Streamlit 应用标题
st.title('🦜🔗 中文小故事生成器')

@st.cache_resource
def get_chain():
    """延迟初始化 LLM 链"""
    # 从 Streamlit Cloud Secrets 获取 API Key
    api_key = st.secrets.get("DEEPSEEK_API_KEY") or st.secrets.get("Deepseek_API_KEY")
    if not api_key:
        available = list(st.secrets.keys())
        st.error(
            f"未找到 DeepSeek API Key！\n\n"
            f"请在 Streamlit Cloud 的 App Secrets 中配置。\n"
            f"当前 secrets 中已有的 key: {available}"
        )
        st.stop()

    prompt = ChatPromptTemplate.from_template("请编写一篇关于{topic}的中文小故事，不超过100字")
    model = ChatOpenAI(
        base_url="https://api.deepseek.com/v1",
        api_key=api_key,
        model="deepseek-chat",
        temperature=0.8
    )
    return prompt | model


# 创建 Streamlit 表单
with st.form('my_form'):
    text = st.text_area('输入主题关键词:', '小白兔')
    submitted = st.form_submit_button('提交')
    if submitted:
        chain = get_chain()
        st.info(chain.invoke({"topic": text}))