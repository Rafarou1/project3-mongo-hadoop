import pandas as pd
import matplotlib.pyplot as plt
import squarify

cases_file = 'cases_per_country.tsv'

try:
    df_cases = pd.read_csv(cases_file, sep='\t', names=['Country', 'TotalCases'])

    df_sorted = df_cases.sort_values('TotalCases', ascending=False)
    df_top50 = df_sorted.head(50)

    labels = [f"{country}\n({cases:,})" for country, cases in zip(df_top50['Country'], df_top50['TotalCases'])]

    plt.figure(figsize=(16, 10))
    
    squarify.plot(sizes=df_top50['TotalCases'], 
                  label=labels, 
                  alpha=0.8,
                  text_kwargs={'fontsize': 8},
                  color=plt.cm.OrRd(df_top50['TotalCases'] / df_top50['TotalCases'].max())
                  )
                  
    plt.title('Analysis 3: Treemap of Top 50 Countries by Total Cases', fontsize=18)
    plt.axis('off')
    plt.savefig('analysis_3_cases_treemap.png')
    plt.clf()
    print("\nSaved 'analysis_3_cases_treemap.png'")

except Exception as e:
    print(f"An error occurred: {e}")