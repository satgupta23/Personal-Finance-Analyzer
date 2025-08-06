import pandas as pd
import matplotlib.pyplot as plt
import os
from fpdf import FPDF

# -------------------------------
# CATEGORY MAPPING
# -------------------------------
# Map expense descriptions to broad categories
CATEGORY_MAP = {
    'GROCERY': ['WALMART', 'ALDI', 'WHOLE FOODS', 'TARGET'],
    'RESTAURANT': ['STARBUCKS', 'MCDONALDS', 'BURGER KING', 'KFC', 'SUBWAY'],
    'TRANSPORT': ['UBER', 'LYFT', 'SHELL', 'BP'],
    'UTILITIES': ['VERIZON', 'COMCAST', 'ELECTRIC'],
    'RENT': ['RENT'],
}

# -------------------------------
# LOAD AND CLEAN DATA
# -------------------------------
def load_data(df):
    """
    Cleans and prepares the transaction data:
    1. Standardizes column names
    2. Validates required columns
    3. Removes invalid rows
    4. Converts dates and descriptions to proper formats
    """
    df.columns = [col.strip().capitalize() for col in df.columns]
    expected_cols = ['Date', 'Description', 'Amount', 'Type']
    for col in expected_cols:
        if col not in df.columns:
            raise ValueError(f"Missing column: {col}")

    # Drop rows with missing critical values
    df.dropna(subset=['Date', 'Amount'], inplace=True)
    df['Date'] = pd.to_datetime(df['Date'])
    df['Description'] = df['Description'].str.upper()
    return df

# -------------------------------
# REPORT DATE RANGE
# -------------------------------
def days_report(df, date_column='Date'):
    """Generates a report of the start date, end date, and duration of the dataset."""
    df[date_column] = pd.to_datetime(df[date_column])
    first_date = df[date_column].min()
    last_date = df[date_column].max()
    days_between = (last_date - first_date).days
    return f"For: Start Date: {first_date.date()}, End Date: {last_date.date()}, Days Between: {days_between}"

# -------------------------------
# INCOME & EXPENSE SUMMARY
# -------------------------------
def inc(df, income=0, expenditure=0):
    """Calculates total income, total expenditure, and net savings."""
    for item in df['Amount']:
        item = float(item)
        if item < 0:
            expenditure += abs(item)
        elif item > 0:
            income += item
    
    summary = {
        'Income': income,
        'Expenditure': expenditure,
        'Savings': income - expenditure
    }
    return summary

# -------------------------------
# CATEGORIZE EXPENSES
# -------------------------------
def categorize_transactions(df):
    """
    Categorizes all negative (expense) transactions 
    based on predefined keywords in CATEGORY_MAP.
    """
    amount_map = {key: 0 for key in CATEGORY_MAP.keys()}
    amount_map['MISCELLANEOUS'] = 0

    for _, row in df[df['Amount'] < 0].iterrows():
        description = row['Description']
        amount = abs(row['Amount'])
        matched = False

        for category, keywords in CATEGORY_MAP.items():
            if any(keyword in description for keyword in keywords):
                amount_map[category] += amount
                matched = True
                break
        
        if not matched:
            amount_map['MISCELLANEOUS'] += amount

    return amount_map

# -------------------------------
# TOP N EXPENSES
# -------------------------------
def top_expenses(df, n=5):
    """Returns the top N largest expense transactions."""
    expenses = df[df['Amount'] < 0].copy()
    expenses['abs_amount'] = expenses['Amount'].abs()
    return expenses.sort_values('abs_amount', ascending=False).head(n)

# -------------------------------
# GENERATE GRAPHS & PDF REPORT
# -------------------------------
def generate_graphs_and_pdf(df, summary, amount_categorized, top_expenses_df, output_dir="output"):
    """
    Creates:
    1. Pie chart of expenses by category
    2. Bar chart of income vs expense vs savings
    3. A polished PDF report with key stats and charts
    """
    os.makedirs(output_dir, exist_ok=True)

    # ----- Pie chart: Spending by Category -----
    categories = list(amount_categorized.keys())
    amounts = list(amount_categorized.values())
    plt.figure(figsize=(6, 6))
    plt.pie(amounts, labels=categories, autopct='%1.1f%%', startangle=140)
    plt.title("Spending by Category")
    pie_path = os.path.join(output_dir, "spending_by_category.png")
    plt.savefig(pie_path, dpi=300, bbox_inches='tight')
    plt.close()

    # ----- Bar chart: Income vs Expense vs Savings -----
    labels = list(summary.keys())
    values = list(summary.values())
    plt.figure(figsize=(6, 4))
    bars = plt.bar(labels, values, color=["green", "red", "blue"])
    plt.title("Income vs Expense vs Savings")
    plt.ylabel("Amount ($)")
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, yval + 100, f"{yval:.2f}", ha='center', va='bottom')
    bar_path = os.path.join(output_dir, "income_vs_expense.png")
    plt.savefig(bar_path, dpi=300, bbox_inches='tight')
    plt.close()

    # ----- PDF Report -----
    pdf_path = os.path.join(output_dir, "finance_report.pdf")
    pdf = FPDF()
    pdf.add_page()

    pdf.set_font("Arial", size=15)
    pdf.cell(200, 10, txt="Personal Finance Report", ln=True, align='C')
    pdf.ln(10)

    pdf.set_font("Arial", size=11)
    pdf.cell(200, 10, txt=days_report(df), ln=True, align='C')
    pdf.ln(10)

    pdf.cell(200, 10, txt="Financial Summary:", ln=True)
    for key, value in summary.items():
        pdf.cell(200, 10, txt=f"{key}: ${value:.2f}", ln=True)
    pdf.ln(10)

    pdf.cell(200, 10, txt="Top Expenses:", ln=True)
    for _, row in top_expenses_df.iterrows():
        date_str = pd.to_datetime(row['Date']).strftime('%Y-%m-%d')
        pdf.cell(200, 10, txt=f"{date_str} - {row['Description']} - ${abs(row['Amount']):.2f}", ln=True)
    pdf.ln(10)

    pdf.cell(200, 10, txt="Spending by Category:", ln=True, align='C')
    pdf.image(pie_path, x=40, w=100)
    pdf.ln(60)

    pdf.cell(200, 10, txt="Income vs Expense vs Savings:", ln=True, align='C')
    pdf.image(bar_path, x=40, w=100)

    pdf.output(pdf_path)
    print(f"PDF Report generated at: {pdf_path}")

# -------------------------------
# MAIN EXECUTION
# -------------------------------
def main():
    """Main entry point for generating the personal finance report."""
    df = pd.read_csv('sample_statement_income_balanced.csv')
    df = load_data(df)

    summary = inc(df)
    amount_categorized = categorize_transactions(df)
    top5 = top_expenses(df)

    generate_graphs_and_pdf(df, summary, amount_categorized, top5)

if __name__ == "__main__":
    main()
