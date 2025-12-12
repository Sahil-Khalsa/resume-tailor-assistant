# JD → Resume Tailor Assistant 🎯

JD → Resume Tailor Assistant is a application that helps you quickly assess how well
a resume matches a specific job description and generates tailored, ATS-friendly resume bullets.

The app takes:

- A **Job Description** (JD)
- **Resume content** (full resume or selected sections)
- An optional **target role title**

and produces:

- A structured breakdown of the JD
- A match analysis between JD and resume
- Tailored resume bullet suggestions aligned with the role

---

## 🚀 Overview

This tool is designed for:

- Candidates applying to multiple similar roles who need **fast JD-specific tailoring**
- Students and early-career engineers who want guidance on **highlighting relevant experience**
- Anyone who wants a more systematic way to align their resume with a JD

Instead of manually scanning a JD and guessing what to tweak, you paste both texts and
get structured, actionable feedback.

---

## ✨ Features

### 1. Job Description Analysis

The app analyzes the JD and returns a breakdown with:

- **JD Summary**
- **Core Responsibilities**
- **Must-Have Skills & Requirements**
- **Nice-to-Have / Preferred Skills**
- **Important Keywords & Phrases**

Output is returned in markdown for readability and easy reuse.

---

### 2. Resume Match Analysis

The system compares the JD with the resume content and identifies:

- **Strengths (Good Match)**  
  Where the resume clearly aligns with the requirements.

- **Gaps / Missing Experience**  
  Areas where the resume is weak or does not mention relevant experience.

- **Potentially Missing Keywords**  
  Skills, tools, or phrases that appear in the JD but are not clearly present
  in the resume (useful for ATS optimization).

- **Suggestions to Improve Resume**  
  Concrete guidance on how to adjust or expand sections to better match the JD.

---

### 3. Tailored Resume Bullets

The app generates **2–8 tailored resume bullets** that:

- Are realistic based on the resume (no invented experience)
- Emphasize **impact, outcomes, and metrics**
- Naturally incorporate important JD keywords
- Are concise and professional (single-line bullets)

These bullets can be copied directly into a resume or used as inspiration.

---

## 🧰 Tech Stack

- **Language:** Python 3.9+
- **Frontend:** Streamlit
- **LLM Integration:** OpenAI Chat Completions API (`openai` Python SDK)
- **Configuration:** `python-dotenv` for environment variable loading

Core logic is implemented in a separate module (`tailor.py`) and the UI in `app.py`.

---

## 📁 Project Structure

```text
day02-jd-resume-tailor/
├── app.py             # Streamlit app (UI and orchestration)
├── tailor.py          # Core analysis and bullet generation logic
├── requirements.txt   # Python dependencies
├── .env.example       # environment variables
└── README.md          # Project documentation
```

- `app.py`  
  Handles:
  - Page layout and form inputs
  - Calls into the analysis functions
  - Displays markdown outputs and provides a download button

- `tailor.py`  
  Implements:
  - `analyze_job_description(...)`
  - `analyze_fit(...)`
  - `generate_tailored_bullets(...)`

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/day02-jd-resume-tailor.git
cd day02-jd-resume-tailor
```

Replace `<your-username>` with your GitHub handle or repository owner.

---

### 2. (Recommended) Create and activate a virtual environment

**Windows (PowerShell):**

```bash
python -m venv .venv
.\.venv\Scripts\Activate
```

**macOS / Linux:**

```bash
python -m venv .venv
source .venv/bin/activate
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

`requirements.txt` includes:

```text
streamlit
python-dotenv
openai
```

You may add version pins later if needed.

---

### 4. Configure environment variables

Create a `.env` file based on the example:

```bash
cp .env.example .env
```

Then open `.env` and set your OpenAI API key:

```text
OPENAI_API_KEY=sk-xxxxxx_your_real_key_here
```

The key is used by the `openai` client in `tailor.py`.  
Make sure `.env` is **not** committed to version control (it should be covered by `.gitignore`).

---

### 5. Run the application

```bash
streamlit run app.py
```

Streamlit will start a local server, generally at:

```text
http://localhost:8501
```

Open that URL in your browser.

---

## ▶️ Usage

### 1. Input Sections

The main page is split into two columns:

- **Left column – Job Description**
  - Paste the full job description, including responsibilities, requirements, and preferred qualifications.

- **Right column – Resume Content**
  - Paste either:
    - Your full resume text, or
    - The most relevant sections (e.g., professional experience + skills).

Below, there is an optional:

- **Target role title** field (e.g., “Software Engineer”, “Machine Learning Engineer”, “Data Scientist”).

---

### 2. Sidebar Settings

On the left sidebar, you can configure:

- **Model**
  - Choose from configured OpenAI models, e.g.:
    - `gpt-4.1-mini`
    - `gpt-4.1`
    - `gpt-4o-mini`

- **Number of tailored bullets**
  - Slider between **2** and **8** bullets (default: 4)

---

### 3. Run the analysis

Once you have:

- Pasted the JD
- Pasted the resume content

Click the **“🔍 Analyze JD & Resume”** button.

The app will:

1. Validate that:
   - `OPENAI_API_KEY` is present
   - JD and resume inputs are not empty

2. Perform three steps:
   - **Job Description Breakdown**
   - **Match Analysis (JD vs Resume)**
   - **Tailored Resume Bullet Generation**

Progress indicators/spinners are shown while each step runs.

---

### 4. Review the results

The results are presented in three sections:

#### 📌 Job Description Breakdown

Markdown output with headings:

- `# JD Summary`
- `# Core Responsibilities`
- `# Must-Have Skills & Requirements`
- `# Nice-to-Have / Preferred Skills`
- `# Important Keywords & Phrases`

#### 🧩 Match Analysis

Markdown output with headings:

- `# Strengths (Good Match)`
- `# Gaps / Missing Experience`
- `# Potentially Missing Keywords`
- `# Suggestions to Improve Resume`

#### ✏️ Tailored Resume Bullets

A list of concise, ATS-friendly bullets starting with `- `.

You can use them directly or adapt them to your own style and details.

---

### 5. Download the analysis

A **“⬇️ Download Analysis (Markdown)”** button is provided.

This exports:

- JD breakdown
- Match analysis
- Tailored bullets

into a single `jd_resume_analysis.md` file that you can:

- Store in your job search notes
- Reopen and refine later
- Attach to your personal portfolio as a demonstration of the tool

---

## 🧠 Internal Design

### `analyze_job_description(...)`

- Role: Structurally analyze the JD.
- Uses a system prompt that enforces headings:
  - Summary
  - Responsibilities
  - Skills (must-have vs nice-to-have)
  - Keywords

This ensures consistent formatting and reliable parsing in future extensions.

---

### `analyze_fit(...)`

- Role: Compare JD against resume content.
- Returns:
  - Strengths
  - Gaps
  - Missing keywords
  - Suggestions

Focused on what matters for:
- Recruiter screening
- ATS keyword matching
- Giving the candidate a concrete improvement checklist

---

### `generate_tailored_bullets(...)`

- Role: Generate N tailored bullets that:
  - Remain realistic given the resume
  - Pull in key skills and tools from the JD
  - Emphasize impact and outcomes
- Output format: **only bullets**, no headings.

The function clamps `num_bullets` between 1 and 8 to avoid extreme outputs.

---

## ⚠️ Limitations

- The tool relies entirely on the quality of:
  - The job description text
  - The resume content you provide  
  Garbage in → garbage out.

- It does **not**:
  - Parse uploaded PDFs/Word files (text only in v1)
  - Guarantee ATS pass (it’s a helper, not a magic ticket)
  - Validate factual claims in bullets (you are responsible for accuracy)

- Model behavior can shift slightly depending on:
  - OpenAI model selected
  - Prompt changes
  - Future model updates

---

## 🔧 Potential Extensions

Some ideas for future versions:

- File upload support for:
  - `.pdf`, `.docx` resumes
  - Auto-extraction of text and sections
- Preset “profiles”:
  - New grad, mid-level, senior templates
- Multiple JDs comparison:
  - Highlight what changes across similar roles
- Keyword scoring and “match score”:
  - Basic quantitative estimate of alignment
- Export to:
  - LaTeX bullet blocks
  - JSON for integration into other tools

---

## 🧪 Development Notes

To experiment or customize:

- Adjust **output structure** or headings:
  - Modify system prompts inside `tailor.py`.

- Change **bullet style**:
  - Update instructions in `generate_tailored_bullets(...)` to change tone or format.

- Add logging:
  - Wrap calls with simple logging for debugging or future analytics.

Always test with real JDs and real resumes to validate usefulness.

---

## 📄 License

```text
MIT License

Copyright (c) 2025 <Your Name>

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights  
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell  
copies of the Software, and to permit persons to whom the Software is  
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in  
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR  
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,  
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE  
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER  
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,  
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN  
THE SOFTWARE.
```
