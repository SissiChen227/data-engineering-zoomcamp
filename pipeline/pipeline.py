import sys
import pandas as pd
print('argv:', sys.argv)
# parameterize the month
month = sys.argv[1] 

df = pd.DataFrame({"day": [1, 2, 3], "number_of_passengers": [4, 5, 6]})
df['month'] = month
print(df.head())

df.to_parquet(f"output_month={month}.parquet")

print(f"Pipeline module loaded successfully,month={month}")