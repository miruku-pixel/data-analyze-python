import pandas as pd

target_file = 'sample_data.xls'

try:
    print(f"Loading {target_file}...")
    df = pd.read_excel(target_file, header=None)
    
    target_row_index = 30
    row_data = df.iloc[target_row_index]
    
    print(f"\n--- 🕵️‍♀️ Debugging Types for Row {target_row_index} ---")
    
    # Check specific columns we rely on
    col_indexes = [1, 4, 6, 10, 14, 30]
    
    for idx in col_indexes:
        val = row_data[idx]
        print(f"Col {idx}: Val='{val}', Type={type(val)}")

except Exception as e:
    print(f"Error: {e}")
