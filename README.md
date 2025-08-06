# 💎 Personal Finance Analyzer & Automated Report Generator

> **Transform raw bank statements into actionable insights with professional PDF reports and visual analytics.**  
> This project combines **data engineering, financial analysis, and automated reporting** into a single **fintech-grade tool**.

---

## ✨ Overview

Most people manually track their expenses in Excel.  
**This tool does it all automatically**:

- ✅ Cleans and standardizes **raw bank statements**  
- ✅ **Categorizes transactions** into Grocery, Restaurants, Transport, etc.  
- ✅ Calculates **income, expenditure, and net savings**  
- ✅ Identifies **top 5 expenses** for immediate insights  
- ✅ Generates a **ready-to-share PDF report** with charts and summaries  

**Think of it as a mini-personal finance dashboard – right in your terminal.**

---

## 🌟 Features

### 🔹 1. Automated Data Processing
- Cleans and validates **raw CSV bank statements**
- Handles **missing or inconsistent entries**
- Converts messy descriptions into **actionable data**

### 🔹 2. Expense Analysis & Categorization
- Categorizes negative transactions into:
  - 🛒 **Grocery**
  - 🍔 **Restaurant**
  - 🚕 **Transport**
  - ⚡ **Utilities**
  - 🏠 **Rent**
  - ❓ **Miscellaneous** (if unmatched)
- **Calculates total income, expenses, and net savings**

### 🔹 3. Data Visualization
- **Pie Chart:** Spending by Category  
- **Bar Chart:** Income vs Expense vs Savings

### 🔹 4. Executive-Grade PDF Report
- **Financial summary table**
- **Top 5 largest expenses**
- **Visual charts embedded directly in the PDF**
- **Auto-generated and professionally formatted**

---

## 🧠 Technical Highlights

- **Python Data Analysis:**  
  - `Pandas` for data cleaning and transformation
- **Data Visualization:**  
  - `Matplotlib` for professional charts
- **Automated Document Generation:**  
  - `FPDF` to create **polished PDF reports**
- **End-to-End Workflow:**  
  - Input: `CSV` bank statement  
  - Output: `PDF Report + Visual Charts` in `/output` folder  

---

## ⚙️ Installation & Setup

1️⃣ **Clone the Repository**
```bash
git clone https://github.com/<your-username>/Finance-Analyzer.git
cd Finance-Analyzer# Personal-Finance-Analyzer
