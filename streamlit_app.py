
import streamlit as st
from gradio_client import Client

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="E-commerce Support AI",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

SPACE_ID = "jaynika/ecommerce-support-chatbot"

# ---------------- SESSION STATE ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None


# ---------------- THEME TOGGLE ----------------
header_left, header_right = st.columns([8, 2])

with header_left:
    st.markdown("## 💬 Support AI")
    st.caption("E-commerce Customer Support Assistant")

with header_right:
    st.write("")
    dark_mode = st.toggle(
        "🌙 Dark mode",
        value=st.session_state.dark_mode
    )

    if dark_mode != st.session_state.dark_mode:
        st.session_state.dark_mode = dark_mode
        st.rerun()


# ---------------- THEME COLORS ----------------
if st.session_state.dark_mode:
    bg = "#212121"
    panel = "#2b2b2b"
    text = "#f5f5f5"
    muted = "#b5b5b5"
    border = "#444444"
    input_bg = "#303030"
else:
    bg = "#ffffff"
    panel = "#f7f7f8"
    text = "#202123"
    muted = "#777777"
    border = "#e5e5e5"
    input_bg = "#ffffff"


# ---------------- CUSTOM CSS ----------------

# ---------------- CUSTOM CSS ----------------
st.markdown(f"""
<style>
    html, body, .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"],
    [data-testid="stMainBlockContainer"],
    [data-testid="stBottom"],
    [data-testid="stBottom"] > div {
        background-color: {bg} !important;
        color: {text} !important;
    }

    [data-testid="stHeader"] {
        background-color: {bg} !important;
    }

    [data-testid="stSidebar"] {
        display: none !important;
    }

    [data-testid="stBottom"] {
        border-top: 1px solid {border} !important;
    }

    [data-testid="stChatInput"],
    [data-testid="stChatInput"] > div {
        background-color: {input_bg} !important;
        border: 1px solid {border} !important;
        border-radius: 14px !important;
    }

    [data-testid="stChatInput"] textarea {
        color: {text} !important;
        background-color: transparent !important;
    }

    [data-testid="stChatMessage"] {
        background-color: {panel} !important;
        color: {text} !important;
        border: 1px solid {border} !important;
        border-radius: 14px;
        padding: 14px;
        margin-bottom: 12px;
    }

    h1, h2, h3, p, label, span {
        color: {text};
    }

    div.stButton > button {
        background-color: {panel} !important;
        color: {text} !important;
        border: 1px solid {border} !important;
        border-radius: 10px;
    }

    div.stButton > button:hover {
        border-color: #888888 !important;
    }

    hr {
        border-color: {border} !important;
    }

    #MainMenu, footer {
        visibility: hidden;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- HUGGING FACE CLIENT ----------------
@st.cache_resource
def get_client():
    return Client(SPACE_ID)


# ---------------- NEW CHAT ----------------
if st.button("＋ New Chat"):
    st.session_state.messages = []
    st.session_state.pending_prompt = None
    st.rerun()

st.divider()


# ---------------- WELCOME SCREEN ----------------
if not st.session_state.messages:

    st.markdown(
        "<div style='text-align:center;padding:90px 10px 35px'>"
        "<h1>How can I help you today?</h1>"
        "<p style='color:" + muted + "'>"
        "Ask me anything about orders, returns, refunds or delivery."
        "</p></div>",
        unsafe_allow_html=True
    )

    suggestions = [
        "Where is my order?",
        "How can I return a product?",
        "My delivery is delayed. What should I do?",
        "My payment was deducted but order was not placed."
    ]

    cols = st.columns(2)

    for i, question in enumerate(suggestions):
        with cols[i % 2]:
            if st.button(
                question,
                key=f"suggestion_{i}",
                use_container_width=True
            ):
                st.session_state.pending_prompt = question
                st.rerun()


# ---------------- CHAT HISTORY ----------------
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# ---------------- CHAT INPUT ----------------
prompt = st.chat_input("Message Support AI...")

if st.session_state.pending_prompt:
    prompt = st.session_state.pending_prompt
    st.session_state.pending_prompt = None


# ---------------- AI RESPONSE ----------------
if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        try:
            with st.spinner("Thinking..."):

                client = get_client()

                # Send only the user's message.
                # Gradio ChatInterface manages conversation history
                # on its own; no history argument is sent here.
                response = client.predict(
                    prompt,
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

        except Exception as error:
            st.error(
                "Unable to connect to AI service. Please try again."
            )
            st.caption(f"Technical detail: {error}")
