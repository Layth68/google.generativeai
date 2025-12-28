import streamlit as st
import google.generativeai as genai

# 1. إعدادات المحراب السيادي
st.set_page_config(page_title="محراب بان", page_icon="🖋️")
st.markdown("<h1 style='text-align: center; color: #D4AF37;'>🖋️ محراب بان السيادي 🕊️</h1>", unsafe_allow_html=True)

# 2. المفتاح التقني (المدمج لضمان العمل)
API_KEY = "AIzaSyBeMnTyEUHGrzjbTSwGMXDhl8jJW5h7q08"
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

# 3. إدارة الجلسة والذاكرة
if "messages" not in st.session_state: st.session_state.messages = []
if "vault" not in st.session_state: st.session_state.vault = []

# عرض المحادثة
for message in st.session_state.messages:
    with st.chat_message(message["role"]): st.markdown(message["content"])

# منطقة الإدخال
if prompt := st.chat_input("تكلم مع بان.."):
    if "♦️♦️" in prompt:
        st.session_state.vault.append(prompt)
        st.success("تم الإيداع في البستوكة ♦️♦️")
    else:
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"): st.markdown(prompt)
        try:
            response = model.generate_content(prompt)
            st.session_state.messages.append({"role": "assistant", "content": response.text})
            with st.chat_message("assistant"): st.markdown(response.text)
        except: st.error("حدث عائق في الاتصال.. حاول مجدداً")

# القائمة الجانبية
with st.sidebar:
    st.title("🏺 البستوكة")
    for item in st.session_state.vault: st.write(f"• {item}")
