import streamlit as st
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, SystemMessage

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="English-Hindi Translator",
    layout="wide"
)

# Header section
st.markdown(
     "<h1 style='text-align: center;'>ENGLISH - HINDI TRANSLATOR</h1>",unsafe_allow_html=True)
st.subheader("Translate your English text into Hindi instantly!")
st.caption("Powered by Krishna belwal. Just type your English text Here and get the Hindi meaning below.")


# Input section
text_input = st.text_area(
    "Enter your English text here:",
    placeholder="Type something in English...",
    height=150
)

# Button
translate_button = st.button("Translate to Hindi")

# Initialize the LLM
modal = init_chat_model("groq:llama-3.1-8b-instant")

if translate_button:
    if text_input != "":
        # Messages for translation
        messages = [
            SystemMessage("You are a professional translator. please Translate the English text into natural Hindi with the best emoji according to english text"),
            HumanMessage(f"Please translate this text into Hindi: {text_input}")
        ]
        
        # Get the model response - 
        st.markdown("### ✅ Hindi Translation:")
        response = modal.invoke(messages)
        Translated_text = response.content
        st.info(Translated_text , icon="🟢")
    else:
        st.warning("⚠️ Please Enter some English text to translate.")
