import pandas as pd

def analyze_dataset():
    # Make sure we point to the correct relative path from the project root
    df = pd.read_csv("data/historical_data.csv")
    print("\n===== DATASET SUMMARY =====")
    print(f"Total Rows: {len(df)}")
    print(f"Total Columns: {len(df.columns)}")
    print("\nColumns:")
    print(df.columns.tolist())
    
    # We will try to match column names gracefully as CSVs may vary slightly
    side_col = next((col for col in df.columns if 'side' in col.lower()), None)
    price_col = next((col for col in df.columns if 'price' in col.lower()), None)
    fee_col = next((col for col in df.columns if 'fee' in col.lower()), None)
    pnl_col = next((col for col in df.columns if 'pnl' in col.lower()), None)

    if side_col:
        print("\nBUY Orders:")
        print(len(df[df[side_col].astype(str).str.upper() == 'BUY']))
        print("\nSELL Orders:")
        print(len(df[df[side_col].astype(str).str.upper() == 'SELL']))

    if price_col:
        print("\nAverage Execution Price:")
        print(df[price_col].mean())

    if fee_col:
        print("\nTotal Fees:")
        print(df[fee_col].sum())

    if pnl_col:
        print("\nTotal Closed PnL:")
        print(df[pnl_col].sum())

if __name__ == "__main__":
    analyze_dataset()
