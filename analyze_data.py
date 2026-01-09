import pandas as pd

target_file = 'sample_data.xls'

try:
    print(f"Loading {target_file}...")
    df = pd.read_excel(target_file, header=None)
    
    # We established Row 30 (index 30) is the main record
    # User says Ref/Desc are at Row 33/34 (Index 32/33)
    
    indices_to_check = [30, 32, 33]
    
    print(f"\n--- 🕵️‍♀️ Inspecting Sequence ---")
    
    for row_idx in indices_to_check:
        print(f"\n--- Row Index {row_idx} ---")
        row_data = df.iloc[row_idx]
        for col_idx, value in enumerate(row_data):
             if pd.notna(value):
                print(f"Col {col_idx}: {value}")

except Exception as e:
    print(f"Error: {e}")
