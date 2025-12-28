import json
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
import matplotlib.dates as mdates

INPUT_FILE = "results.json"


def visualize_data():
    print("📊 Loading data for visualization...")

    with open(INPUT_FILE, 'r', encoding='utf-8') as f:
        raw_data = json.load(f)

    clean_data = []
    for entry in raw_data:
        if entry['data'] and entry['data']['date'] and entry['data']['total']:
            clean_data.append(entry['data'])

    df = pd.DataFrame(clean_data)
    print(f"🧹 Found {len(df)} valid entries out of {len(raw_data)} files.")

    # Date Parsing logic
    def parse_date(date_str):
        # Added more formats for robustness
        formats = ['%d/%m/%Y', '%d-%m-%y', '%d.%m.%y', '%d/%m/%y', '%Y-%m-%d']
        for fmt in formats:
            try:
                return datetime.strptime(date_str, fmt)
            except ValueError:
                continue
        return None

    df['parsed_date'] = df['date'].apply(parse_date)
    df = df.dropna(subset=['parsed_date'])
    df = df.sort_values(by='parsed_date')

    print(f"✅ Data ready to plot: {len(df)} entries.")

    # --- PLOTTING ---
    plt.figure(figsize=(12, 6))

    # Plot line
    plt.plot(df['parsed_date'], df['total'], marker='o', linestyle='-', color='#2962FF', alpha=0.7, label='Daily Spend')

    # Titles and Labels (English)
    plt.title('Spending Analysis Over Time', fontsize=16, fontweight='bold')
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Amount ($)', fontsize=12)

    # Grid and Layout
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.gcf().autofmt_xdate()

    # Format X Axis to show months better
    ax = plt.gca()
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))

    # Statistics Box
    total_spent = df['total'].sum()
    avg_spent = df['total'].mean()
    max_spent = df['total'].max()

    text_str = f"Total: ${total_spent:,.2f}\nAverage: ${avg_spent:,.2f}\nMax: ${max_spent:,.2f}"

    # Place text box
    plt.text(0.02, 0.95, text_str, transform=plt.gca().transAxes, fontsize=10,
             verticalalignment='top', bbox=dict(boxstyle='round', facecolor='#E3F2FD', edgecolor='#2962FF', alpha=0.8))

    print("-" * 30)
    print(text_str)
    print("-" * 30)

    print("📈 Displaying chart...")
    plt.show()


if __name__ == "__main__":
    visualize_data()