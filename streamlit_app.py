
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

if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False


# ---------------- THEME COLORS ----------------
if st.session_state.dark_mode:
bg = "#ffffff"
panel = "#f7f7f8"
text = "#202123"
muted = "#777777"
border = "#e5e5e5"
input_bg = "#ffffff"
else:
    bg = "#ffffff"
    panel = "#f7f7f8"
    text = "#202123"
    muted = "#777777"
    border = "#e5e5e5"
    input_bg = "#ffffff"


# ---------------- CUSTOM CSS ----------------

st.markdown(f"""
<style>
    /* Overall white theme */
    html, body, .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"],
    [data-testid="stMainBlockContainer"],
    [data-testid="stBottom"],
    [data-testid="stBottom"] > div {
        background-color: #ffffff !important;
        color: #202123 !important;
    }

    /* Header */
    [data-testid="stHeader"] {
        background-color: #ffffff !important;
    }

    /* Hide sidebar */
    [data-testid="stSidebar"] {
        display: none !important;
    }

    /* Bottom input area */
    [data-testid="stBottom"] {
        background-color: #ffffff !important;
        border-top: 1px solid #eeeeee !important;
    }

    /* Chat input */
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

    /* Chat messages */
    [data-testid="stChatMessage"] {
        background-color: #f7f7f8 !important;
        color: #202123 !important;
        border: 1px solid #e5e5e5 !important;
        border-radius: 14px !important;
        padding: 14px !important;
        margin-bottom: 12px !important;
    }

    [data-testid="stChatMessage"] p {
        color: #202123 !important;
    }

    /* Headings and text */
    h1, h2, h3, p, label {
        color: #202123 !important;
    }

    .agent-title {
        font-size: 30px;
        font-weight: 700;
        color: #202123;
        padding-top: 8px;
    }

    .welcome-title {
        font-size: 38px;
        font-weight: 700;
        color: #202123;
        text-align: center;
    }

    /* Error messages */
    [data-testid="stAlert"] {
        background-color: #ffffff !important;
        color: #202123 !important;
        border: 1px solid #e5e5e5 !important;
        border-radius: 12px !important;
    }

    [data-testid="stAlert"] p {
        color: #202123 !important;
    }

    /* Main content spacing */
    [data-testid="stMainBlockContainer"] {
        padding-top: 1rem !important;
    }

    /* Hide Streamlit branding */
    #MainMenu, footer {
        visibility: hidden;
    }
</style>
""", unsafe_allow_html=True)



# ---------------- HUGGING FACE CLIENT ----------------
@st.cache_resource
def get_client():
    return Client(SPACE_ID)



# ---------------- TOP HEADER ----------------
header_left, header_right = st.columns([8, 2])

with header_left:
    st.markdown(
        """
        <div style="
            text-align: center;
            font-size: 40px;
            font-weight: 800;
            padding-top: 25px;
            padding-bottom: 15px;
            margin-right:-200px;
        ">
            💬 Support AI Agent
        </div>
        """,
        unsafe_allow_html=True
    )

with header_right:
    dark_mode = st.toggle(
        "🌙 Dark mode",
        value=st.session_state.dark_mode
    )

    if dark_mode != st.session_state.dark_mode:
        st.session_state.dark_mode = dark_mode
        st.rerun()

# No st.divider() here — horizontal line removed



# ---------------- WELCOME SCREEN ----------------
if not st.session_state.messages:
    st.markdown(
        """
        <div style="
            text-align: center;
            padding:35px 10px 30px;
            font-size: 38px;
            font-weight: 700;
        ">
            How can I help you today?
        </div>
        """,
        unsafe_allow_html=True
    )



# ---------------- DISPLAY CONVERSATION HISTORY ----------------
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# ---------------- CHAT INPUT ----------------
prompt = st.chat_input("Message...")


# ---------------- AI RESPONSE ----------------
if prompt:

    # Display and save user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate assistant response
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
            st.error(
                "Unable to connect to AI service. Please try again."
            )
            st.caption(f"Technical detail: {error}")
