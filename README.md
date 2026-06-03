# 📊 MarketMind AI

### AI-Powered Strategic Intelligence & Market Research Platform

MarketMind AI is a GenAI-powered strategic consulting platform that helps users generate professional market research reports, competitor analysis, industry insights, and strategic recommendations using Large Language Models and real-time market intelligence.

The platform combines Google Gemini 2.5 Flash with external market research APIs to produce consulting-style reports similar to those used by strategy teams, analysts, and business consultants.

---

## 🚀 Features

### 📈 Company Analysis

* Company Overview
* SWOT Analysis
* Competitor Insights
* Market Trends
* Strategic Recommendations
* Executive Summary

### ⚔️ Company Comparison

* Business Model Comparison
* Strengths & Weaknesses Analysis
* Market Positioning
* Competitive Advantages
* Strategic Risk Assessment

### 🏭 Industry Analysis

* Industry Overview
* Market Size & Growth
* Key Players
* Emerging Trends
* Opportunities & Risks
* Future Outlook

### 🎯 Strategic Scenario Simulator

Analyze business scenarios such as:

* Market Entry
* Geographic Expansion
* Product Launches
* Pricing Strategy Changes
* Cost Reduction Initiatives
* Strategic Partnerships

### 📊 Executive Dashboard

Visual representation of:

* Growth Potential
* Competitive Intensity
* Business Risk
* Investment Attractiveness
* Strategic Score

### 📰 Market Intelligence

* Real-time company news
* Industry developments
* Market trends
* External research integration

### 📄 PDF Report Generation

Generate downloadable consulting-style executive reports.

---

# 🏗️ System Architecture

```text
User Input
      │
      ▼
Search API (Serper)
      │
      ▼
Context Builder
      │
      ▼
Gemini 2.5 Flash
      │
      ▼
Analysis Engine
      │
      ├── SWOT Analysis
      ├── Competitor Analysis
      ├── Industry Analysis
      ├── Porter's Five Forces
      └── Scenario Simulation
      │
      ▼
Executive Dashboard
      │
      ▼
PDF Report Export
```

---

# 🛠️ Tech Stack

### Frontend

* Streamlit

### AI & LLM

* Google Gemini 2.5 Flash

### APIs

* Serper API (Market Intelligence)

### Data Processing

* Pandas

### Reporting

* FPDF

### Backend Language

* Python

---

# 📂 Project Structure

```text
marketmind-ai/
│
├── app.py
│
├── prompts/
│   ├── company_prompt.py
│   ├── comparison_prompt.py
│   ├── industry_prompt.py
│   └── scenario_prompt.py
│
├── services/
│   ├── ai_service.py
│   └── search_service.py
│
├── utils/
│   ├── pdf_generator.py
│   ├── parser.py
│   └── dashboard_utils.py
│
├── assets/
│   └── logo.png
│
├── styles.css
│
├── requirements.txt
├── .env
└── README.md
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/MarketMind-AI.git

cd MarketMind-AI
```

## Create Virtual Environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file:

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY

SERPER_API_KEY=YOUR_SERPER_API_KEY
```

---

# ▶️ Run Application

```bash
streamlit run app.py
```

Application will be available at:

```text
http://localhost:8501
```

---



# 🎯 Example Use Cases

### Business Analyst

Analyze companies and industries for strategic insights.

### Consultant

Generate SWOT analyses, competitive intelligence, and market reports.

### Startup Founder

Understand industry dynamics and market opportunities.

### Students & Researchers

Perform structured market and industry research.

---

# 🔮 Future Enhancements

* Competitor Intelligence Dashboard
* Advanced Risk Matrix
* Interactive Data Visualizations
* Multi-Company Benchmarking
* Industry Trend Forecasting
* Cloud Deployment Monitoring

---

# 📈 Key Learnings

Through this project, the following concepts were implemented:

* Prompt Engineering
* Generative AI Applications
* API Integration
* Market Intelligence Systems
* Strategic Analysis Frameworks
* Dashboard Development
* Report Automation
* Modular Software Architecture

---

# 👨‍💻 Author

**Luv Neekhra**

