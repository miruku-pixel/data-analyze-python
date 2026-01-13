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



