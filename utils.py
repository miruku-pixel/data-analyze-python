import pandas as pd
import datetime

def parse_complex_excel(file_upload):
    """
    Parses the messy Excel file by iterating through rows and 
    extracting data based on known column indices.
    """
    # 1. Read the entire sheet without assuming a header
    # header=None means row 0 is just data, not column names
    df_raw = pd.read_excel(file_upload, header=None)
    
    cleaned_data = []
    
    # 2. Iterate through every row
    # iterrows() gives us the index and the row data for each line
    for index, row in df_raw.iterrows():
        
        try:
            date_val = row[6]
            type_val = row[4]
            
            # Check if it's a valid date object (Timestamp or python datetime) and type is not empty
            # xlrd (for .xls) often returns datetime.datetime, while openpyxl returns pd.Timestamp
            is_valid_date = isinstance(date_val, (pd.Timestamp, datetime.datetime))
            
            if is_valid_date and pd.notna(type_val):
                
                # 4. Extract the primary columns
                record = {
                    "Period": row[1],
                    "Type": row[4],
                    "Date": date_val,
                    "Doc_ID": row[10],
                    "Reference": row[14],
                    "Amount": row[30]
                }
                
                # 5. Advanced Extraction (Peek Ahead)
                # We need to look at index + 2 (Ref) and index + 3 (Desc)
                # Check bounds first
                if index + 3 < len(df_raw):
                    try:
                        # Row + 2: Ref
                        row_ref = df_raw.iloc[index + 2]
                        if str(row_ref[4]).strip().startswith('Ref'):
                            record['Ref_Details'] = row_ref[6]
                            
                        # Row + 3: Desc
                        row_desc = df_raw.iloc[index + 3]
                        if str(row_desc[4]).strip().startswith('Desc'):
                            record['Description'] = row_desc[6]
                            
                    except Exception:
                        pass # If pattern breaks, just keep what we have
                
                cleaned_data.append(record)
                
        except Exception:
            continue
            
    # 5. Convert our list of clean dictionaries into a nice DataFrame
    df_clean = pd.DataFrame(cleaned_data)
    
    return df_clean

def summarize_data(df):
    """
    Calculates key metrics and groupings for the report.
    """
    # Force convert Amount to numeric, just in case
    df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce').fillna(0)
    
    metrics = {
        "Total_Amount": df['Amount'].sum(),
        "Transaction_Count": len(df),
        "Average_Amount": df['Amount'].mean(),
        "By_Type": df.groupby('Type')['Amount'].sum().reset_index(),
        "By_Period": df.groupby('Period')['Amount'].sum().reset_index(),
        "By_Date": df.groupby('Date')['Amount'].sum().reset_index()
    }
    
    return metrics

from fpdf import FPDF
import tempfile

class PDFReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Automated Financial Report', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def generate_pdf_report(df, metrics):
    """
    Generates a PDF report and returns the file bytes.
    """
    pdf = PDFReport()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    
    # 1. Executive Summary
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, "Executive Summary", ln=True)
    pdf.set_font("Arial", size=12)
    
    pdf.cell(0, 10, f"Total Revenue: ${metrics['Total_Amount']:,.2f}", ln=True)
    pdf.cell(0, 10, f"Total Transactions: {metrics['Transaction_Count']}", ln=True)
    pdf.cell(0, 10, f"Average Transaction: ${metrics['Average_Amount']:,.2f}", ln=True)
    pdf.ln(10)
    
    # 2. Breakdown by Type
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, "Revenue by Type", ln=True)
    pdf.set_font("Arial", size=12)
    
    for index, row in metrics['By_Type'].iterrows():
        pdf.cell(0, 10, f"{row['Type']}: ${row['Amount']:,.2f}", ln=True)
        
    pdf.ln(5)
    
    # 2b. Breakdown by Period (New)
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, "Revenue Trends (By Period)", ln=True)
    pdf.set_font("Arial", size=12)
    
    for index, row in metrics['By_Period'].iterrows():
        # Clean period name just in case
        period_name = str(row['Period'])
        pdf.cell(0, 10, f"Period {period_name}: ${row['Amount']:,.2f}", ln=True)
        
    pdf.ln(10)

    # 3. Detailed Data (First 50 rows)
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, "Detailed Transactions (Top 50)", ln=True)
    pdf.set_font("Arial", size=10)
    
    # Simple Table Header
    pdf.set_fill_color(200, 220, 255)
    pdf.cell(30, 10, "Date", 1, 0, 'C', fill=True)
    pdf.cell(40, 10, "Type", 1, 0, 'C', fill=True)
    pdf.cell(60, 10, "Ref/Desc", 1, 0, 'C', fill=True)
    pdf.cell(30, 10, "Amount", 1, 1, 'C', fill=True)
    
    # Table Rows
    for index, row in df.head(50).iterrows():
        # Format Date
        date_str = pd.to_datetime(row['Date']).strftime('%Y-%m-%d')
        
        # Combine Ref/Desc for space
        ref_desc = str(row.get('Ref_Details', ''))[:25] # Truncate to fit
        
        pdf.cell(30, 10, date_str, 1)
        pdf.cell(40, 10, str(row['Type']), 1)
        pdf.cell(60, 10, ref_desc, 1)
        pdf.cell(30, 10, f"${row['Amount']:,.2f}", 1, 1, 'R')
        
    # Python's fpdf2 output to bytes
    return pdf.output()

