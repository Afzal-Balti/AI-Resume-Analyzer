# AI Resume Analyzer

A beginner-friendly Python project. Upload a PDF resume and get simple feedback about skills, experience level, and keywords — **no paid APIs** and **no heavy AI models**.

## What does this app do?

1. You upload a PDF resume in the browser.
2. The app reads the text from the PDF.
3. It checks for common skills (Python, Java, ML, etc.).
4. It guesses your experience level (Beginner / Intermediate / Advanced) using simple rules.
5. It shows which job-related keywords appear in your resume.

Think of it as a **smart checklist**, not ChatGPT.

## Project structure

```
AI Resume Analyzer/
├── app.py                 # Main Streamlit app (run this)
├── requirements.txt       # Python packages to install
├── README.md              # This file
└── samples/
    └── sample_resume.txt  # Example resume text for testing
```

## Prerequisites

- **Python 3.8 or newer** ([python.org](https://www.python.org/downloads/))
- Windows, Mac, or Linux

## Step-by-step installation (Windows)

### 1. Open a terminal in the project folder

```bash
cd "m:\AI Resume Analyzer"
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
venv\Scripts\activate
```

On Mac/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Run the app

```bash
streamlit run app.py
```

Your browser should open to **http://localhost:8501**. If not, copy that address into your browser.

To stop the app, press `Ctrl+C` in the terminal.

## How to test

1. Open `samples/sample_resume.txt`.
2. Copy the text into Word or Google Docs.
3. Export or **Save as PDF**.
4. Upload that PDF in the app.

Or use any real resume PDF that has **selectable text** (not a scanned photo).

## How the analysis works (simple explanation)

| Feature | How it works |
|--------|----------------|
| **Skill detection** | The app has a list of words like "python", "java", "machine learning". If the word appears in your resume text, it counts as found. |
| **Experience level** | It adds points for phrases like "3 years", words like "senior" or "intern", and how many skills were found. Then it maps the score to Beginner / Intermediate / Advanced. |
| **Keyword matching** | You can use default keywords (teamwork, agile, etc.) or add your own in the sidebar. The app checks if each word appears in the resume. |

All matching is **case-insensitive** (Python = python).

## Google Colab (optional)

Colab is possible but **running on your PC is easier** for Streamlit.

If you want to try Colab:

1. Upload `app.py` and `requirements.txt` to a notebook.
2. Run: `!pip install -r requirements.txt`
3. Run: `!streamlit run app.py` — you may need extra setup (e.g. ngrok) to see the UI in the browser.

For beginners, use **local installation** above.

## Troubleshooting

| Problem | What to try |
|--------|-------------|
| `streamlit` not found | Run `pip install -r requirements.txt` again with venv activated |
| No text extracted from PDF | PDF might be an image scan. Use a text-based PDF from Word/Docs |
| App won't open | Manually visit http://localhost:8501 |
| Wrong skills detected | Short words like "ai" can match inside other words; that's normal for this simple demo |

## Requirements (packages)

- **streamlit** — web interface
- **pdfplumber** — read text from PDF files

## License

Free to use for learning and school projects.
