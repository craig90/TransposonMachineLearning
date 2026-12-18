import pandas as pd

df_raw = pd.read_csv('data/TE_feature_extraction_dataset.csv')

print(len(df_raw))
## full dataset without Maverick/Polinton
df_filtered = df_raw[df_raw['TE_Order'] != "Maverick/Polinton"] 
print(len(df_filtered))
df_filtered.to_csv('data/TE_feature_extraction_dataset_without_maverickpolinton.csv')
