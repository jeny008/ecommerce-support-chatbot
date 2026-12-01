
import streamlit as st
from gradio_client import Client

st.set_page_config(
    page_title="Customer Support",
    page_icon="💬",
    layout="wide"
)

SPACE_ID = "jaynika/ecommerce-support-chatbot"

# Session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False

# Theme toggle
left, right = st.columns([8, 2])

with right:
    dark_mode = st.toggle(
        "🌙 Dark mode",
        value=st.session_state.dark_mode
    )

    if dark_mode != st.session_state.dark_mode:
        st.session_state.dark_mode = dark_mode
        st.rerun()

# Theme colors
if st.session_state.dark_mode:
    bg = "#212121"
    panel = "#2b2b2b"
    text = "#f5f5f5"
    border = "#444444"
    input_bg = "#303030"
else:
    bg = "#ffffff"
    panel = "#f7f7f8"
    text = "#202123"
    border = "#e5e5e5"
    input_bg = "#ffffff"

# CSS
st.markdown(f"""
<style>
    html, body, .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"],
    [data-testid="stMainBlockContainer"],
    [data-testid="stBottom"],
    [data-testid="stBottom"] > div {{
        background-color: {bg} !important;
        color: {text} !important;
    }}

    [data-testid="stHeader"] {{
        background-color: {bg} !important;
    }}

    [data-testid="stSidebar"] {{
        display: none !important;
    }}

    [data-testid="stBottom"] {{
        border-top: 1px solid {border} !important;
    }}

    [data-testid="stChatInput"],
    [data-testid="stChatInput"] > div {{
        background-color: {input_bg} !important;
        border: 1px solid {border} !important;
        border-radius: 14px !important;
    }}

    [data-testid="stChatInput"] textarea {{
        color: {text} !important;
        background-color: transparent !important;
    }}

    [data-testid="stChatMessage"] {{
        background-color: {panel} !important;
        color: {text} !important;
        border: 1px solid {border} !important;
        border-radius: 14px;
        padding: 14px;
        margin-bottom: 12px;
    }}

    h1, h2, h3, p, label, span {{
        color: {text};
    }}

    #MainMenu, footer {{
        visibility: hidden;
    }}
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def get_client():
    return Client(SPACE_ID)


# Welcome screen
if not st.session_state.messages:
    st.markdown(
        "<div style='text-align:center;padding:110px 10px 45px'>"
        "<h1>How can I help you today?</h1>"
        "</div>",
        unsafe_allow_html=True
    )


# Display conversation
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Chat input
prompt = st.chat_input("Message...")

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
            st.error("Unable to connect to AI service. Please try again.")
            st.caption(f"Technical detail: {error}")
