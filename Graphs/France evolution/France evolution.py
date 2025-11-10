import pandas as pd
import matplotlib.pyplot as plt

file_name = 'france_data.jsonl'

try:
    df = pd.read_json(file_name, lines=True)
    
    print("--- DataFrame Info ---")
    df.info()
    
    print("\n--- DataFrame Head ---")
    print(df.head())
    
    df['dateRep'] = pd.to_datetime(df['dateRep'], format='%d/%m/%Y')
    
    df = df.sort_values('dateRep')
    
    df['cases_7day_avg'] = df['cases'].rolling(window=7).mean()
    df['deaths_7day_avg'] = df['deaths'].rolling(window=7).mean()

    print("\n--- Processed DataFrame Head (with rolling avg) ---")
    print(df.head())

    plt.figure(figsize=(12, 6))
    plt.plot(df['dateRep'], df['cases'], label='Daily Cases', color='lightblue', alpha=0.6)
    plt.plot(df['dateRep'], df['cases_7day_avg'], label='7-Day Rolling Average', color='blue', linestyle='--')
    plt.title('Analysis 1: Daily New COVID-19 Cases in France', fontsize=16)
    plt.xlabel('Date')
    plt.ylabel('Number of Cases')
    plt.legend()
    plt.grid(True, which='both', linestyle='--', linewidth=0.5)
    plt.tight_layout()
    plt.savefig('analysis_1_france_cases.png')
    plt.clf()
    print("\nSaved 'analysis_1_france_cases.png'")

    plt.figure(figsize=(12, 6))
    plt.plot(df['dateRep'], df['deaths'], label='Daily Deaths', color='salmon', alpha=0.6)
    plt.plot(df['dateRep'], df['deaths_7day_avg'], label='7-Day Rolling Average', color='red', linestyle='--')
    plt.title('Analysis 1: Daily New COVID-19 Deaths in France', fontsize=16)
    plt.xlabel('Date')
    plt.ylabel('Number of Deaths')
    plt.legend()
    plt.grid(True, which='both', linestyle='--', linewidth=0.5)
    plt.tight_layout()
    plt.savefig('analysis_1_france_deaths.png')
    plt.clf()
    print("Saved 'analysis_1_france_deaths.png'")

except Exception as e:
    print(f"An error occurred: {e}")