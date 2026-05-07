# Loading a JSON file

import pandas as pd

df = pd.read_json("pandas\\dataJSON.json")

print(f"\nThe following are the courses offered at Coders Academy:\n\n{df.to_string()}\n")