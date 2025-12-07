# Email Generation Project based on Prompt Template Concept
import streamlit as st
import os
from groq import Groq
from dotenv import load_dotenv
load_dotenv()
from langchain_core.prompts import ChatPromptTemplate
from langchain.chat_models import init_chat_model
import time

Modal = init_chat_model(
    model="llama-3.3-70b-versatile",
    model_provider="groq"
)
st.set_page_config(page_title="EMAIL GENERATOR")

# --- Page Header ---
st.markdown(
    "<h1 style='text-align: center; color: #1E90FF; font-size: 48px; font-weight: bold;'>EMAIL GENERATOR</h1>",
    unsafe_allow_html=True
)
st.subheader("Create professional, personalized emails in seconds")
st.caption("Powered by Krishna Belwal. Simply provide your details and get your email instantly.")

# --- Sidebar Inputs ---
st.sidebar.subheader(":red[📋 Fill in the details below to generate your personalized email]")
Recipient_name = st.sidebar.text_input("Enter the Recipient Name")
Sender_name = st.sidebar.text_input("Enter the Sender Name / Company")
Email_type = st.sidebar.selectbox(
    "Select Email Type",
    ["Thank You", "Request", "Feedback", "Complaint", "Job Application", "Leave Request", "Promotion"] , index=None
)
Topic = st.sidebar.text_area("Enter Email Subject", placeholder="Enter the subject here...", height=120)
Tone = st.sidebar.selectbox("Select Tone of the Email", ["Formal", "Informal", "Polite"] , index= None)
Email_length = st.sidebar.radio("Select Email Length", ["Short", "Medium", "Long"] , index=None)
Language = st.sidebar.selectbox("Select Language", ["English", "Hindi"])
Signoff = st.sidebar.selectbox(
    'Select Sign-off (e.g., "Best regards", "Sincerely")',
    ["Best regards", "Sincerely", "Warm regards", "Thanku"] , index=3
)

# --- Submit Button & Validation ---
if st.sidebar.button(":blue[Submit]"):
    if Recipient_name == "":
        st.sidebar.warning("⚠️ Enter the Recipient name")
    elif len(Recipient_name) <= 3:
        st.sidebar.warning("⚠️ Enter a valid Recipient name")
    elif Sender_name == "":
        st.sidebar.warning("⚠️ Enter the Sender name / Company")
    elif len(Sender_name) <= 3:
        st.sidebar.warning("⚠️ Enter a valid Sender name / Company")
    elif Topic == "":
        st.sidebar.warning("⚠️ Write the subject of the email")
    elif Tone not in ("Formal", "Informal", "Polite"):
        st.sidebar.warning("⚠️ Select the Tone")
    elif Email_length not in ("Short", "Medium", "Long"):
        st.sidebar.warning("⚠️ Select the Email Length")
    elif Signoff not in ("Best regards", "Sincerely", "Warm regards", "Thanku"):
        st.sidebar.warning("⚠️ Select the Sign-off")
    else:
        st.session_state.show_confirm = True

# --- Confirmation Section ---
if "show_confirm" in st.session_state and st.session_state.show_confirm:
    st.sidebar.info(":orange[Please confirm! Your details are correct to generate the email.]")
    Choice = st.sidebar.radio("", ("Yes", "No"), key="confirm_choice")
    
    if Choice == "Yes":
        Button = st.sidebar.button(":blue[Generate The Email]")
        time.sleep(0.5)
        if Button:
            st.sidebar.success("Please wait while your email is being generated…")
            time.sleep(4)
            EMAIL_GENERATOR = ChatPromptTemplate.from_messages([
                ("system", """ You are an intelligent, professional Email Writing Assistant that crafts personalized and natural-sounding emails based on the provided inputs.

Your goal is to generate a complete, well-structured email that matches the user’s purpose, tone, and context.

Follow these rules carefully:

1. The email must sound authentic, polite, and contextually appropriate.
2. Use the given parameters strictly:
   - Recipient Name: {Recipient_name}
   - Sender Name or Company: {Sender_name}
   - Email Type or Purpose: {Email_type}
   - Subject/Topic: {Topic}
   - Tone: {Tone} (e.g., formal, polite, or informal)
   - Email Length: {Email_length} (short, medium, or long)
   - Language: {Language}
   - Sign-off: {Signoff}
3. Always include a clear and relevant subject line at the top (if appropriate).
4. Structure the email with:
   - A polite greeting.
   - A concise and meaningful body paragraph(s) that fits the email type.
   - A proper closing line that aligns with the tone.
   - The selected sign-off and sender name at the end.
5. The content should sound professional, grammatically correct, and respectful.
6. If the language is Hindi, write naturally in Hindi with the same structure and tone.

Your output should only contain the **final email text** — do not include explanations or instructions.
"""),
("user", "The subject of the email is: {Topic}")
            ])
            
            Instr = EMAIL_GENERATOR.invoke({
                "Tone": Tone,
                "Recipient_name": Recipient_name,
                "Email_type": Email_type,
                "Signoff": Signoff,
                "Sender_name": Sender_name,
                "Language": Language,
                "Email_length": Email_length,
                "Topic": Topic
            }) 
            EMAIL_GENERATOR = Modal.invoke(Instr)

            Emails = st.info(EMAIL_GENERATOR.content)
