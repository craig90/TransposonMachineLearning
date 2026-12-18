import pandas as pd

df_train_preprocessed = pd.read_csv("PreprocessedForWeka/TE_feature_extraction_dataset_for_weka.csv")

print("Training dataset counts:")
print(df_train_preprocessed["Final_Class"].value_counts())
print(df_train_preprocessed["Final_Class"].count)

# this was to see the value counts from the original test output from TE-Atlas
# which was only using the first 99 sequences from the test set
df_tester_preprocessed = pd.read_csv("PreprocessedForWeka/TE_FINAL_tester_for_weka.csv")

print("\nTesting dataset counts:")
print(df_tester_preprocessed["Final_Class"].value_counts())
print(df_tester_preprocessed["Final_Class"].count)


print("\nFull testing dataset counts:")

df_tester_raw = pd.read_csv("data/!FINAL_DROSO_GREENLAND_STRONGYL_tester.csv")
print("Everything:")
print(df_tester_raw["TE_Order"].value_counts())