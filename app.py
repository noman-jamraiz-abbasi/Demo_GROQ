
import streamlit as st
from groq import Groq

# Page configuration
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Custom styling
st.markdown("""
<style>
    .main {
        background-color: #f8f9fa;
    }
    h1 {
        text-align: center;
        color: #4F46E5;
    }
    .stChatMessage {
        border-radius: 12px;
    }
</style>
""", unsafe_allow_html=True)

# Initialize Groq client
try:
    client = Groq(
        api_key=st.secrets["GROQ_API_KEY"]
    )
except Exception:
    st.error("Groq API key not found. Please configure Streamlit Secrets.")
    st.stop()

# Sidebar
with st.sidebar:
    st.title("🤖 AI Chatbot")
    st.write("Powered by Groq API")
    st.caption("Model: GPT-OSS 20B")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.caption("Built with Python & Streamlit")

# Main heading
st.title("💬 AI Assistant")
st.write("Ask me anything. I'm here to help!")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
prompt = st.chat_input("Type your message here...")

if prompt:
    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=[
                        {
                            "role": "system",
                            "content": "You are a helpful AI assistant. "
                                       "Provide clear and concise answers."
                        }
                    ] + st.session_state.messages,
                    temperature=0.7,
                    max_completion_tokens=2048
                )

                answer = response.choices[0].message.content

                st.markdown(answer)

                # Save assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Something went wrong: {str(e)}")
