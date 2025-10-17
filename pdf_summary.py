

import os
import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from PyPDF2 import PdfReader


os.environ["GOOGLE_API_KEY"] = "YOUR_API_KEY" # write you gemini api key  


# --- Streamlit Page Config ---
st.set_page_config(page_title="📘 Gemini File Summarizer", page_icon="🧠", layout="centered")

st.title("📘 Gemini File Summarizer")
st.write("Upload a **PDF** or **TXT** file and let Gemini summarize it for you using LangChain 🚀")

# --- Sidebar ---
st.sidebar.header("⚙️ Settings")
summary_type = st.sidebar.radio("Select summary type", ["short", "detailed"])

# --- File Upload Section ---
uploaded_file = st.file_uploader("📂 Upload your file (.pdf or .txt)", type=["pdf", "txt"])

# --- Function to extract text from files ---
def extract_text(file):
    text = ""
    if file.name.endswith(".pdf"):
        pdf_reader = PdfReader(file)
        for page in pdf_reader.pages:
            text += page.extract_text() or ""
    elif file.name.endswith(".txt"):
        text = file.read().decode("utf-8")
    return text.strip()

# --- Initialize Gemini model ---
llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    temperature=0.4
)

# --- Define summarization prompt ---
template = """
You are an expert document summarizer.
Summarize the following content into a {summary_type} summary:
------------------------
{text}
------------------------

Make sure the summary is clear, concise, and retains all important points.
"""

prompt = PromptTemplate(
    input_variables=["text", "summary_type"],
    template=template
)

# --- Create the LangChain summarization chain ---
summarizer = LLMChain(llm=llm, prompt=prompt)

# --- Summarize button ---
if st.button("✨ Summarize File"):
    if uploaded_file is None:
        st.warning("⚠️ Please upload a file first.")
    else:
        with st.spinner("Extracting and summarizing... ⏳"):
            try:
                # Extract text
                text = extract_text(uploaded_file)
                if not text:
                    st.error("❌ Could not extract any text from the file.")
                else:
                    # Limit text to avoid token overflow
                    if len(text) > 15000:
                        st.info("📏 Large file detected, summarizing first 15000 characters.")
                        text = text[:15000]

                    summary = summarizer.run({"text": text, "summary_type": summary_type})
                    st.success("✅ Summary generated successfully!")
                    st.subheader("🪄 Summary Output:")
                    st.write(summary)

                    # Option to download summary
                    st.download_button(
                        label="💾 Download Summary",
                        data=summary,
                        file_name="summary.txt",
                        mime="text/plain"
                    )
            except Exception as e:
                st.error(f"An error occurred: {str(e)}")

