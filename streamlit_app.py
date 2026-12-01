
import streamlit as st
from gradio_client import Client
import time

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="StyleCare | Customer Support",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #faf8fa;
}

[data-testid="stSidebar"] {
    background: #211b26;
}

[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

.brand {
    font-size: 27px;
    font-weight: 800;
    letter-spacing: -1px;
    color: #28202b;
}

.brand span {
    color: #e83e78;
}

.hero {
    background: linear-gradient(120deg, #302333, #70405d);
    padding: 35px;
    border-radius: 18px;
    color: white;
    margin: 12px 0 24px 0;
}

.hero h1 {
    font-size: 30px;
    font-weight: 800;
    margin-bottom: 8px;
}

.hero p {
    color: #f4e9f0;
    font-size: 14px;
}

.section-title {
    font-size: 19px;
    font-weight: 750;
    color: #302333;
    margin: 22px 0 12px 0;
}

.info-card {
    background: white;
    padding: 18px;
    border: 1px solid #eee7ed;
    border-radius: 14px;
    min-height: 105px;
}

.info-card b {
    color: #302333;
    font-size: 15px;
}

.info-card p {
    color: #817783;
    font-size: 12px;
}

div.stButton > button {
    border-radius: 10px;
    border: 1px solid #eadce5;
    background: white;
    color: #493443;
    font-weight: 600;
    min-height: 43px;
}

div.stButton > button:hover {
    border-color: #e83e78;
    color: #e83e78;
}

[data-testid="stChatMessage"] {
    background: white;
    border: 1px solid #f0e8ef;
    border-radius: 14px;
    padding: 12px;
}

[data-testid="stChatInput"] {
    border-color: #e8dce5;
}

.online {
    color: #20a66b;
    font-size: 12px;
    font-weight: 600;
}

.footer {
    text-align: center;
    color: #9b909b;
    font-size: 11px;
    padding: 25px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "api_history" not in st.session_state:
    st.session_state.api_history = []

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None

# ---------------- MODEL CONNECTION ----------------
@st.cache_resource
def get_chat_client():
    return Client("jaynika/ecommerce-support-chatbot")

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown("""
    <div style="font-size:25px;font-weight:800;margin:10px 0 4px">
        ✦ Style<span style="color:#ff6b9a">Care</span>
    </div>
    <p style="font-size:12px;color:#c7b9c8">
        YOUR SHOPPING SUPPORT ASSISTANT
    </p>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("**SUPPORT CATEGORIES**")

    categories = {
        "📦  Order Tracking": "My order has not been delivered. What should I do?",
        "↩️  Returns & Refunds": "How can I return a product and get a refund?",
        "🚚  Delivery Issues": "My delivery is delayed. What should I do?",
        "💳  Payments": "My payment was deducted but the order was not placed."
    }

    for label, prompt in categories.items():
        if st.button(label, use_container_width=True):
            st.session_state.pending_prompt = prompt
            st.rerun()

    st.divider()

    if st.button("＋  New Conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.api_history = []
        st.session_state.pending_prompt = None
        st.rerun()

    st.markdown("""
    <div style="margin-top:35px;padding:14px;background:#342a39;border-radius:12px">
        <div style="font-weight:700">✦ AI Support</div>
        <p style="font-size:12px;color:#d4c6d5">
            Powered by your fine-tuned Qwen3 assistant.
        </p>
        <span style="color:#6fe0a7;font-size:11px">● Model hosted on Hugging Face</span>
    </div>
    """, unsafe_allow_html=True)

# ---------------- MAIN HEADER ----------------
st.markdown("""
<div class="brand">Style<span>Care</span> ✦</div>
<div class="online">● Your AI shopping assistant is ready</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>Shopping made easier. ✨</h1>
    <p>Need help with an order, return, refund or delivery? We're here for you.</p>
    <div style="font-size:12px;margin-top:18px;color:#f8dce9">
        PERSONALIZED SUPPORT &nbsp; • &nbsp; QUICK ANSWERS &nbsp; • &nbsp; ALWAYS HERE
    </div>
</div>
""", unsafe_allow_html=True)

# ---------------- QUICK HELP CARDS ----------------
if not st.session_state.messages:
    st.markdown('<div class="section-title">How can we help you today?</div>',
                unsafe_allow_html=True)

    cols = st.columns(4)
    quick_actions = [
        ("📦", "Track Order", "Check what to do when your order is delayed."),
        ("↩️", "Return Item", "Get help with returns and refunds."),
        ("🚚", "Delivery Help", "Resolve delivery-related questions."),
        ("💳", "Payment Help", "Get help with payment problems.")
    ]

    prompts = [
        "My order has not been delivered. What should I do?",
        "How can I return a product and get a refund?",
        "My delivery is delayed. What should I do?",
        "My payment was deducted but the order was not placed."
    ]

    for i, col in enumerate(cols):
        emoji, title, desc = quick_actions[i]
        with col:
            st.markdown(f"""
            <div class="info-card">
                <div style="font-size:23px">{emoji}</div>
                <b>{title}</b>
                <p>{desc}</p>
            </div>
            """, unsafe_allow_html=True)

            if st.button("Get help →", key=f"quick_{i}",
                         use_container_width=True):
                st.session_state.pending_prompt = prompts[i]
                st.rerun()

# ---------------- CHAT HISTORY ----------------
st.markdown('<div class="section-title">💬 Chat with StyleCare</div>',
            unsafe_allow_html=True)

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------- SEND MESSAGE ----------------
prompt = st.chat_input("Ask anything about your shopping experience...")

if st.session_state.pending_prompt:
    prompt = st.session_state.pending_prompt
    st.session_state.pending_prompt = None

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        placeholder = st.empty()

        try:
            placeholder.markdown("Thinking... ✨")

            client = get_chat_client()

            response = client.predict(
                message=prompt,
                history=st.session_state.api_history,
                api_name="/chat"
            )

            answer = response if isinstance(response, str) else str(response)

            placeholder.markdown(answer)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

            st.session_state.api_history.extend([
                {"role": "user", "content": prompt},
                {"role": "assistant", "content": answer}
            ])

        except Exception as e:
            placeholder.error(
                "Sorry, the AI service is temporarily unavailable. "
                "Please try again in a moment."
            )
            st.error(f"Connection detail: {e}")

st.markdown("""
<div class="footer">
    StyleCare AI · Fine-tuned Qwen3-1.7B · Built with Streamlit
    <br>Never share your OTP, password or full card details.
</div>
""", unsafe_allow_html=True)
