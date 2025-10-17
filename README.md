

# 🧠 AI Text Summarizer

### 📘 Overview

**AI Text Summarizer** is a powerful web app built using **Google Gemini**, **LangChain**, and **Streamlit**.
It allows users to **upload PDF or TXT files**, automatically extract the text, and generate a **short or detailed summary** using **Gemini’s large language model**.

This tool is perfect for students, researchers, and professionals who need to quickly understand long documents or articles.

---

## 🚀 Features

✅ Upload `.pdf` or `.txt` files
✅ Automatically extract text from uploaded files
✅ Choose between **short** or **detailed** summary
✅ Generate summaries using **Google Gemini** via LangChain
✅ Download the generated summary as a `.txt` file
✅ Simple, clean, and responsive Streamlit interface

---

## 🧩 Tech Stack

| Component          | Technology Used                    |
| ------------------ | ---------------------------------- |
| **LLM (AI Model)** | Google Gemini (`gemini-2.0-flash`) |
| **Framework**      | LangChain                          |
| **Frontend / UI**  | Streamlit                          |
| **File Parsing**   | PyPDF2                             |
| **Language**       | Python 3.9+                        |

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Kartik87580/AI-Text-Summarizer.git
cd AI-Text-Summarizer
```

### 2️⃣ Create Virtual Environment (Recommended)

```bash
python -m venv venv
venv\Scripts\activate    # For Windows
source venv/bin/activate # For macOS/Linux
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Add Your Gemini API Key

Set your **Google Gemini API key** in your environment:

#### Windows (PowerShell)

```bash
setx GOOGLE_API_KEY "YOUR_API_KEY_HERE"
```

#### macOS/Linux

```bash
export GOOGLE_API_KEY="YOUR_API_KEY_HERE"
```

or directly inside `pdf_summary.py`:

```python
os.environ["GOOGLE_API_KEY"] = "YOUR_API_KEY_HERE"
```

---

## ▶️ Run the App

```bash
streamlit run pdf_summary.py
```

Then open the link shown in the terminal (usually `http://localhost:8501`).

---

## 📁 Project Structure

```
AI-Text-Summarizer/
│
├── pdf_summary.py        # Main Streamlit application
├── requirements.txt      # All required dependencies
├── README.md             # Project documentation
└── sample_files/         # (Optional) Example PDF/TXT files
```

---

## 📦 Requirements

Example `requirements.txt`:

```text
langchain==0.3.4
langchain-google-genai==0.3.0
google-generativeai==0.8.3
streamlit==1.38.0
PyPDF2==3.0.1
python-dotenv==1.0.1
rich==13.9.3
```

Install all with:

```bash
pip install -r requirements.txt
```

---

## 🧠 How It Works

1. The user uploads a `.pdf` or `.txt` file.
2. The app extracts the text (using **PyPDF2** or file decoding).
3. LangChain formats the text using a **prompt template**.
4. Gemini (`gemini-2.0-flash`) processes the prompt and returns a summary.
5. The summary is displayed and can be downloaded.

---

## 💡 Future Improvements

🚀 Support `.docx` files (Word documents)
🗂️ Summarize multiple files together
📑 Add keyword extraction
🎨 Add dark/light theme toggle
💾 Store previous summaries locally

---

## 👨‍💻 Author

**Developed by:** [Kartik Jambucha]


---



