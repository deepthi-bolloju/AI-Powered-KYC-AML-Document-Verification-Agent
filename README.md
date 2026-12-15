# KYC/AML Document Verification Agent

## 📌 Project Overview

KYC/AML Document Verification Agent is a document verification system designed to simplify the customer onboarding process by checking identity and address documents.

The system uses Python and LangGraph to extract customer details, verify the provided information, identify mismatches, and generate risk scores with human review.

## 🎯 Objectives

- Automate the initial KYC document verification process.
- Extract customer details from uploaded documents.
- Verify customer information.
- Identify missing or mismatched details.
- Generate basic risk scores.
- Improve the efficiency of customer onboarding.

## 🛠️ Technologies Used

- Python
- LangGraph
- Streamlit
- PyMuPDF
- Tesseract OCR
- Regular Expressions (RegEx)

## ⚙️ Key Features

- Upload identity and address documents.
- Extract text from PDF and image files.
- Identify customer details such as name, date of birth, and address.
- Verify information across documents.
- Detect missing or mismatched details.
- Generate rule-based risk scores.
- Human-in-the-loop review system.
- Downloadable verification reports.

## 🚀 Installation and Setup

**Step 1: Clone the repository**

```bash
git clone https://github.com/deepthi-bolloju/KYC-AML-Document-Verification-Agent.git
```

**Step 2: Navigate to the project folder**

```bash
cd KYC-AML-Document-Verification-Agent
```

**Step 3: Create a virtual environment**

```bash
python -m venv .venv
```

**Step 4: Activate the virtual environment**

```bash
.venv\Scripts\activate
```

**Step 5: Install dependencies**

```bash
pip install -r requirements.txt
```

**Step 6: Run the project**

```bash
streamlit run app.py
```

## 💡 Applications

- Banking and financial services.
- Customer onboarding.
- Identity document verification.
- Financial compliance support.
- Initial risk assessment.

## 🔮 Future Enhancements

- Integrate Large Language Models (LLMs).
- Add database connectivity.
- Implement advanced document verification.
- Integrate authorized PEP and sanctions screening.
- Improve risk assessment accuracy.
