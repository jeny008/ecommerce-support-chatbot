
import streamlit as st
from gradio_client import Client

# ---------------- CONFIG ----------------
st.set_page_config(
    page_title="E-commerce Support AI",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="expanded"
)

SPACE_ID = "jaynika/ecommerce-support-chatbot"

# ---------------- SIMPLE CSS ----------------
st.markdown("""
<style>
    .stApp {
        background: #ffffff;
    }

    [data-testid="stSidebar"] {
        background: #f7f7f8;
        border-right: 1px solid #e5e5e5;
    }

    .main-title {
        font-size: 25px;
        font-weight: 700;
        color: #202123;
        margin-bottom: 4px;
    }

    .subtitle {
        font-size: 14px;
        color: #777777;
        margin-bottom: 25px;
    }

    .welcome {
        text-align: center;
        padding-top: 90px;
        padding-bottom: 30px;
    }

    .welcome h1 {
        font-size: 30px;
        font-weight: 650;
        color: #303030;
    }

    .welcome p {
        font-size: 15px;
        color: #777777;
    }

    [data-testid="stChatMessage"] {
        border-radius: 12px;
        padding: 12px;
    }

    [data-testid="stChatInput"] {
        border-radius: 14px;
    }

    div.stButton > button {
        border-radius: 9px;
        text-align: left;
        border: 1px solid #e5e5e5;
        background: transparent;
    }

    div.stButton > button:hover {
        border-color: #888888;
    }

    #MainMenu, footer {
        visibility: hidden;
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


# ---------------- HUGGING FACE CLIENT ----------------
@st.cache_resource
def get_client():
    return Client(SPACE_ID)


# ---------------- SIDEBAR ----------------
with st.sidebar:

    st.markdown("## 💬 Support AI")
    st.caption("E-commerce Customer Assistant")

    st.divider()

    if st.button("＋  New Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.api_history = []
        st.session_state.pending_prompt = None
        st.rerun()

    st.divider()

    st.markdown("### Support Categories")

    categories = {
        "📦 Order Tracking":
            "My order has not been delivered. What should I do?",

        "↩️ Returns & Refunds":
            "How can I return a product and get a refund?",

        "🚚 Delivery Issues":
            "My delivery is delayed. What should I do?",

        "💳 Payment Issues":
            "My payment was deducted but my order was not placed."
    }

    for category, question in categories.items():
        if st.button(category, use_container_width=True):
            st.session_state.pending_prompt = question
            st.rerun()

    st.divider()

    st.caption("Powered by Fine-tuned Qwen3-1.7B")
    st.caption("Hosted on Hugging Face")


# ---------------- MAIN AREA ----------------
st.markdown(
    '<div class="main-title">E-commerce Support Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Ask anything about your orders, returns, delivery or payments.</div>',
    unsafe_allow_html=True
)


# ---------------- WELCOME SCREEN ----------------
if not st.session_state.messages:
    st.markdown("""
    <div class="welcome">
        <h1>How can I help you today?</h1>
        <p>Your AI assistant is ready to answer your shopping questions.</p>
    </div>
    """, unsafe_allow_html=True)


# ---------------- DISPLAY CHAT HISTORY ----------------
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# ---------------- CHAT INPUT ----------------
prompt = st.chat_input("Message Support AI...")

if st.session_state.pending_prompt:
    prompt = st.session_state.pending_prompt
    st.session_state.pending_prompt = None


# ---------------- GENERATE RESPONSE ----------------
if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        try:
            with st.spinner("Generating response..."):

                client = get_client()

                response = client.predict(
                    message=prompt,
                    history=st.session_state.api_history,
                    api_name="/respond"
                )

                answer = (
                    response
                    if isinstance(response, str)
                    else str(response)
                )

            st.markdown(answer)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

            st.session_state.api_history.extend([
                {"role": "user", "content": prompt},
                {"role": "assistant", "content": answer}
            ])

        except Exception as error:

            st.error(
                "Unable to connect to the AI service. "
                "Please try again."
            )

            st.caption(f"Technical detail: {error}")

