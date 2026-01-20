import streamlit as st
import google.generativeai as genai

# 1. 這裡隱藏您的邏輯設定 (不要給朋友看這段程式)
SYSTEM_INSTRUCTION = """
這裡貼上您在 AI Studio 寫好的系統指令 (System Instruction)。
朋友在網頁介面上完全看不到這段文字。
"""

st.set_page_config(page_title="AI 助手", layout="centered")
st.title("🤖 專屬 AI 工具")

# 設定 API Key (部署時會設定為環境變數，確保安全)
api_key = st.secrets["GOOGLE_API_KEY"]
genai.configure(api_key=api_key)

if "messages" not in st.session_state:
    st.session_state.messages = []

# 顯示對話歷史
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 使用者輸入
if prompt := st.chat_input("請輸入您的問題..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 呼叫模型
    model = genai.GenerativeModel(
        model_name="gemini-1.5-pro",
        system_instruction=SYSTEM_INSTRUCTION
    )
    
    response = model.generate_content(prompt)
    
    with st.chat_message("assistant"):
        st.markdown(response.text)
        st.session_state.messages.append({"role": "assistant", "content": response.text})
