import kagglehub
import pandas as pd

path = kagglehub.dataset_download("joelwilson/2012-2016-presidential-elections")
df = pd.read_csv(path + "/1976-2016-president.csv")

print(df.head())