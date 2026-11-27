# Career-Copilot

**An AI-powered career assistant for job analysis, skill matching, and evidence-grounded resume optimization.**

Career-Copilot is an AI application designed to help job seekers understand job requirements, identify relevant skills, and better communicate their existing experience for target roles.

The long-term goal is to support career transitions and personalized job applications by connecting job requirements with candidates' real skills and professional experience.

**Current Version:** v0.1 — JD Skill Analysis MVP  
**Status:** Early Development

---

## 1. Project Overview

Job seekers often struggle to understand job requirements and communicate how their experience aligns with a target position.

This becomes especially challenging when:

- Transitioning into a new industry or professional role.
- Applying to similar positions with different job requirements.
- Identifying which previous experiences are relevant to a target job.
- Adapting resume descriptions without misrepresenting actual responsibilities or achievements.

Career-Copilot aims to address these challenges through AI-assisted job analysis, skill matching, and targeted resume optimization.

Rather than simply generating a matching score, the goal is to help users understand **which parts of their experience support a job requirement, where evidence is missing, and how to communicate relevant experience more effectively.**

## 2. Current MVP

The first version focuses on **JD Skill Analysis**, establishing the structured job requirement data needed for future resume matching and optimization.

### Features

**Job Description Analysis**
- Accept job descriptions through a Streamlit interface.
- Identify the job title when explicitly mentioned.
- Extract required and preferred skills using an LLM.

**Skill Classification**
- Categorize extracted skills as technical, product, soft, domain, or other.
- Classify requirement levels as required, preferred, or unspecified.
- Normalize skill names and merge duplicates through LLM instructions.

**Structured Output**
- Request JSON-formatted responses from the model.
- Parse model output into Python data structures.
- Validate expected fields and data types.

**Evidence Verification**
- Extract supporting quotations from the original JD.
- Check whether each quotation exists in the source text.
- Separate results that pass quote verification from those requiring review.

**Basic Reliability**
- Detect empty, truncated, or invalid model responses.
- Handle API authentication, rate-limit, connection, and service errors.
- Provide user-friendly error messages.
- Record technical errors using Python logging.

## 3. Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application logic and validation |
| Streamlit | Web user interface |
| DeepSeek API | LLM-based job description analysis |
| OpenAI Python SDK | Access DeepSeek through its OpenAI-compatible API |
| python-dotenv | Environment variable management |
| JSON | Structured model output |
| Python logging | Basic application error logging |

## 4. How It Works

The current MVP follows this workflow:

1. **JD Input:** The user pastes a job description.
2. **LLM Analysis:** DeepSeek extracts the job title, skills, categories, requirement levels, and supporting evidence.
3. **Structured Output:** The model returns JSON-formatted results.
4. **Data Validation:** Python checks the response structure and field types.
5. **Evidence Verification:** The application checks whether evidence quotations appear in the original JD.
6. **Result Display:** Streamlit presents the extracted skills and separates results requiring review.

### Example Output

```json
{
  "job_title": "AI Product Manager",
  "skills": [
    {
      "name": "Python",
      "category": "technical",
      "requirement": "required",
      "evidence": "Experience with Python"
    },
    {
      "name": "Communication",
      "category": "soft",
      "requirement": "required",
      "evidence": "Strong communication skills are required"
    }
  ]
}
```

*Illustrative output. Actual results depend on the submitted job description.*

## 5. Getting Started

### Prerequisites

- Python 3.13 (used during development)
- A DeepSeek API Key
- Git

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/Career-Copilot.git
cd Career-Copilot
```

Replace `YOUR_USERNAME` with the actual GitHub username.

**2. Create a virtual environment**

```bash
python3 -m venv .venv
```

Activate the environment:

macOS / Linux:

```bash
source .venv/bin/activate
```

Windows:

```powershell
.venv\Scripts\Activate.ps1
```

**3. Install dependencies**

```bash
python -m pip install -r requirements.txt
```

**4. Configure the API Key**

Create a `.env` file in the project root:

```dotenv
DEEPSEEK_API_KEY=your_deepseek_api_key
```

The API Key must be kept private and must not be committed to GitHub.

**5. Run the application**

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal, usually `http://localhost:8501`.

## 6. Current Limitations

Career-Copilot v0.1 is an early-stage MVP, not a production-ready recruitment system.

- **Quote verification is not semantic verification.** An evidence quotation may appear in the JD without correctly supporting the extracted skill.
- The LLM may misinterpret negation, ambiguous requirements, or conditional statements.
- Skill extraction has not yet been systematically evaluated using a manually annotated dataset.
- Skill normalization currently relies primarily on prompting rather than a standardized skills taxonomy.
- Resume matching, personalized rewriting, and job recommendations are not implemented.
- User authentication, persistent data storage, and usage quotas are not included.

The application is designed to support job seekers' decisions, not to make automated hiring decisions.

## 7. Product Roadmap

### Phase 1 — JD Skill Extraction

- [x] JD input interface
- [x] LLM-based skill extraction
- [x] Skill category and requirement-level classification
- [x] JSON parsing and data structure validation
- [x] Evidence quotation verification
- [x] Basic API error handling
- [ ] Complete end-to-end verification of the latest MVP

### Phase 2 — Skill Extraction Evaluation

- [ ] Build a manually annotated dataset of 10 job descriptions.
- [ ] Evaluate precision, recall, and F1.
- [ ] Analyze missing, incorrect, and duplicated skills.
- [ ] Improve negation and requirement-level classification.
- [ ] Evaluate semantic consistency between extracted skills and supporting evidence.

### Phase 3 — Resume–JD Matching

- [ ] Extract skills and experience from resumes.
- [ ] Match candidate evidence against specific job requirements.
- [ ] Distinguish fully matched, partially matched, not matched, and insufficient-evidence cases.
- [ ] Identify skill gaps and missing evidence.
- [ ] Generate explainable matching results.

### Phase 4 — JD-Tailored Resume Optimization

- [ ] Identify transferable skills from previous experience, especially for career transitions.
- [ ] Rewrite resume bullet points to emphasize capabilities relevant to a target JD.
- [ ] Adapt descriptions for different roles and companies.
- [ ] Highlight relevant actions, contributions, and verified achievements.
- [ ] Provide original-versus-revised comparisons and supporting evidence.
- [ ] Validate rewritten content against the candidate's original experience to reduce fabricated claims.

### Phase 5 — Job Recommendation

- [ ] Develop an initial recommendation system using normalized skills and rule-based matching.
- [ ] Recommend relevant roles based on experience and career goals.
- [ ] Evaluate embedding-based semantic retrieval when justified by data scale and retrieval needs.
- [ ] Introduce candidate retrieval and reranking when necessary.

### Future Production Improvements

- [ ] User authentication and usage quotas
- [ ] Persistent data storage
- [ ] API cost and usage monitoring
- [ ] Reliability monitoring and retry strategies
- [ ] Deployment and multi-user testing

## 8. Development Documentation

The project development process, technical decisions, implementation challenges, and planned improvements are documented in:

[Development Log](docs/development-log.md)

## 9. Development Principles

- **User Value First:** Prioritize real job-seeking problems over unnecessary technical complexity.
- **Evidence-Grounded Outputs:** Connect important conclusions and recommendations to source evidence.
- **Truthful Resume Optimization:** Never fabricate responsibilities, skills, achievements, or quantitative results.
- **Evaluation-Driven Development:** Use testing and error analysis to guide improvements.
- **Incremental Development:** Validate each feature before expanding system complexity.
- **Cost–Quality Balance:** Consider accuracy, response latency, API costs, and maintainability.

---

**Project Status:** v0.1 — Initial MVP

Career-Copilot is under active development. The current release focuses on JD skill analysis as the foundation for future career matching and evidence-grounded resume optimization.