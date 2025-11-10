import pandas as pd
import matplotlib.pyplot as plt
import squarify

rates_file = 'rates_per_country.tsv'
cases_file = 'cases_per_country.tsv'

try:
    df_rates = pd.read_csv(rates_file, sep='\t', names=['Country', 'FatalityRate'])
    df_cases = pd.read_csv(cases_file, sep='\t', names=['Country', 'TotalCases'])

    df_merged = df_rates.merge(df_cases, on='Country', how='left')

    df_filtered = df_merged[df_merged['TotalCases'] > 10000]

    df_sorted = df_filtered.sort_values('FatalityRate', ascending=False)

    print("--- Filtered & Sorted DataFrame Head ---")
    print(df_sorted.head())

    top_50_rates = df_sorted.head(50)

    labels = [f"{country}\n({rate:.2f}%)" for country, rate in zip(top_50_rates['Country'], top_50_rates['FatalityRate'])]

    plt.figure(figsize=(16, 10))
    
    squarify.plot(sizes=top_50_rates['FatalityRate'], 
                  label=labels, 
                  alpha=0.8,
                  text_kwargs={'fontsize': 8},
                  color=plt.cm.YlOrBr(top_50_rates['FatalityRate'] / top_50_rates['FatalityRate'].max())
                  )
                  
    plt.title('Analysis 4: Treemap of Top 50 Countries by Fatality Rate (min. 10,000 cases)', fontsize=18)
    plt.axis('off')
    plt.savefig('analysis_4_rates_treemap.png')
    plt.clf()
    print("\nSaved 'analysis_4_rates_treemap.png'")

except Exception as e:
    print(f"An error occurred: {e}")