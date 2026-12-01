
import streamlit as st
from gradio_client import Client

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Support AI Agent",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

SPACE_ID = "jaynika/ecommerce-support-chatbot"


# ---------------- SESSION STATE ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []


# ---------------- WHITE THEME ----------------
bg = "#ffffff"
panel = "#f7f7f8"
text = "#202123"
border = "#e5e5e5"


# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
    html, body, .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"],
    [data-testid="stMainBlockContainer"] {
        background-color: #ffffff !important;
        color: #202123 !important;
    }

    [data-testid="stHeader"] {
        background-color: #ffffff !important;
    }

    [data-testid="stSidebar"] {
        display: none !important;
    }

    [data-testid="stMainBlockContainer"] {
        max-width: 1100px !important;
        padding-top: 1rem !important;
        padding-bottom: 2rem !important;
        margin: auto !important;
    }

    /* Chat messages */
    [data-testid="stChatMessage"] {
        background-color: #f7f7f8 !important;
        color: #202123 !important;
        border: 1px solid #e5e5e5 !important;
        border-radius: 14px !important;
        padding: 14px 18px !important;
        margin-bottom: 12px !important;
    }

    [data-testid="stChatMessage"] p {
        color: #202123 !important;
        font-size: 16px !important;
        line-height: 1.6 !important;
    }

    /* Chat input area */
    [data-testid="stBottom"] {
        background-color: #ffffff !important;
        border-top: 1px solid #eeeeee !important;
    }

    [data-testid="stBottom"] > div {
        max-width: 1100px !important;
        margin: auto !important;
        background-color: #ffffff !important;
    }

    [data-testid="stChatInput"],
    [data-testid="stChatInput"] > div {
        background-color: #ffffff !important;
        border: 1px solid #dddddd !important;
        border-radius: 14px !important;
    }

    [data-testid="stChatInput"] textarea {
        color: #202123 !important;
        background-color: #ffffff !important;
    }

    [data-testid="stChatInput"] textarea::placeholder {
        color: #888888 !important;
        opacity: 1 !important;
    }

    /* Headings */
    h1, h2, h3, p, label {
        color: #202123 !important;
    }

    /* Error message */
    .custom-error {
        background-color: #ffffff;
        color: #202123;
        border: 1px solid #dddddd;
        border-radius: 14px;
        padding: 18px 22px;
        margin: 10px 0;
        font-size: 16px;
    }

    #MainMenu, footer {
        visibility: hidden;
    }
</style>
""", unsafe_allow_html=True)


# ---------------- HUGGING FACE CLIENT ----------------
@st.cache_resource
def get_client():
    return Client(
        SPACE_ID,
        token=st.secrets["HG_AI_AGENT"]
    )


# ---------------- TOP HEADER ----------------
st.markdown("""
<div style="
    text-align: center;
    font-size: 40px;
    font-weight: 800;
    padding-top: 20px;
    padding-bottom: 15px;
    color: #202123;
">
    💬 Support AI Agent
</div>
""", unsafe_allow_html=True)


# ---------------- WELCOME SCREEN ----------------
if not st.session_state.messages:
    st.markdown("""
    <div style="
        text-align: center;
        padding: 45px 10px 35px;
        font-size: 38px;
        font-weight: 700;
        color: #202123;
    ">
        How can I help you today?
    </div>
    """, unsafe_allow_html=True)


# ---------------- CONVERSATION HISTORY ----------------
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# ---------------- CHAT INPUT ----------------
prompt = st.chat_input("Message...")


# ---------------- AI RESPONSE ----------------
if prompt:

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate AI response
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

            # Save assistant response
            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as error:

            st.markdown("""
            <div class="custom-error">
                Unable to connect to AI service. Please try again.
            </div>
            """, unsafe_allow_html=True)

            st.caption(f"Technical detail: {error}")
