# P04 — Exam Preparation Planner from Question Papers
### Prompt Engineering Mini Project | Atria Institute of Technology | ISE

---

## 📁 Project Structure

```
P04-Exam-Planner/
├── index.html                                  ← GitHub Pages landing portal
├── README.md                                   ← You are here
├── prompts/
│   └── prompt_log.md                           ← All prompt versions (V1→V4) with CLEAR framework
├── prototype/
│   ├── exam_planner.py                         ← Python prototype (CLI)
│   ├── P04_Exam_Preparation_Planner.ipynb      ← Google Colab notebook
│   └── index.html                              ← Web-based interactive prototype
├── test_cases/
│   └── evaluation.md                           ← 10 test cases with results & failure analysis
├── report/
│   ├── P04_Project_Report.pdf                  ← Ready-to-submit PDF report
│   ├── project_report.md                       ← Markdown source of report
│   ├── PROJECT_REPORT_PRINT.html               ← Printable HTML report
│   ├── generate_pdf.py                         ← Script to regenerate the PDF report
│   └── sample_ai_outputs.md                    ← Sample Gemini/ChatGPT outputs
└── presentation/
    └── slides.html                             ← 10-slide HTML presentation (use arrow keys)
```

## 🚀 Quick Start

### Run the Python Prototype
```bash
python prototype/exam_planner.py
```

### Run the Web Chatbot (Upload Model / Past Papers)
Open `prototype/index.html` in any browser (or `index.html` for the full project portal):
- Upload `.pdf` or `.txt` model/previous question papers (or paste paper text, or click **Load 5 Sample DBMS Papers**).
- The chatbot extracts topics & marks automatically, ranks topics (Chain 1), builds a personalized timetable (Chain 2), runs a feasibility check (Chain 3), and tracks completed topics.
- Optionally enter a Gemini API key in the top bar for live LLM answers alongside the built-in offline analyzer.

### View the Presentation
Open `presentation/slides.html` in any browser. Use **arrow keys** or **buttons** to navigate.

## 🌐 Deploy to GitHub & GitHub Pages

1. Create a new empty repository on GitHub (e.g., `P04-Exam-Planner`).
2. Push this local repository:
   ```bash
   git remote add origin https://github.com/<YOUR-USERNAME>/P04-Exam-Planner.git
   git push -u origin main
   ```
3. In your GitHub repository, open **Settings → Pages**:
   - **Source:** Deploy from a branch
   - **Branch:** `main` / `/ (root)` → **Save**
4. Your live site will be available at `https://<YOUR-USERNAME>.github.io/P04-Exam-Planner/`.

## 📝 What to Do Before Submitting

1. **Add your team names and USNs** in:
   - `report/generate_pdf.py` (then re-run `python report/generate_pdf.py` to update `P04_Project_Report.pdf`)
   - `report/project_report.md`
   - `presentation/slides.html` (Slide 1 & 10)
   - `prototype/exam_planner.py` (top comment)

2. **Add screenshots** to the report (Section 4.5 / Section 6.3)

3. **Practice the live demo** — make sure both prototypes run

4. **Every member should be able to explain the entire project**

## 🎓 Team Members

| Name | USN | Role |
|------|-----|------|
| [Name] | [USN] | Prompt Designer |
| [Name] | [USN] | Prototype Developer |
| [Name] | [USN] | Tester & Evaluator |
| [Name] | [USN] | Documentation & Demo Lead |

**Faculty:** Chethan B K  
**Subject:** Prompt Engineering (BPEGI515D)
