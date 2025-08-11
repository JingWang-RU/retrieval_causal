from datasets import load_dataset
import pandas as pd
import numpy as np
from datasets import Dataset

import os
import json
# Path to folder containing your JSON files
input_folder = "treatment_outcomes"
output_folder = "treatmenet_updated"
# Make output directory if it doesn't exist
os.makedirs(output_folder, exist_ok=True)
first_param_device = next(model.parameters()).device

if first_param_device.type == 'cuda':
    print("Model is on GPU.")
elif first_param_device.type == 'cpu':
    print("Model is on CPU.")

   
# Loop through all JSON files in the input folder
for filename in os.listdir(input_folder):
    if filename.endswith(".json"):
        input_path = os.path.join(input_folder, filename)
        with open(input_path, "r") as f:
            data = json.load(f)
        # You can define how you get the pmcid — from filename or inside the data
        # Here we assume you extract pmcid from filename, like "123456.json" → "123456"
        # index = os.path.splitext(filename)[0]
        index = int(os.path.splitext(filename)[0].split('_')[1])
        pmcid = comb[index]
        data["pmcid"] = pmcid

        # Save the updated JSON
        output_filename = f"treatout_{pmcid}.json"
        output_path = os.path.join(output_folder, output_filename)
        with open(output_path, "w") as f:
            json.dump(data, f, indent=2)

        print(f"Saved {output_filename}")

path = "./"#/data/wangj47/script/annote/activelearning/data/"
dataset = pd.read_csv(path + "amar_longcovid_yesno.csv")
dataset.loc[dataset["pmcid"] == 10077184, "label"] = 0
dataset.loc[dataset["pmcid"] == 10476922, "label"] = 0
dataset.loc[dataset["pmcid"] == 8366195, "label"] = 0
dataset.loc[dataset["pmcid"] == 8608684, "label"] = 0

from sklearn.model_selection import StratifiedKFold
import pandas as pd
path = "./"#/data/wangj47/script/annote/activelearning/data/"
df = pd.read_csv(path + "amar_longcovid_yesno.csv")
# Assign folds
skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
df["fold"] = -1

for fold_idx, (_, val_idx) in enumerate(skf.split(df["content"], df["label"])):
    df.loc[val_idx, "fold"] = fold_idx

# Save just pmcid + fold for later use
df[["pmcid", "fold"]].to_csv("5fold_pmcid_splits.csv", index=False)
splits = pd.read_csv("5fold_pmcid_splits.csv")
full_data = pd.read_csv(path + "amar_longcovid_yesno.csv")
# For fold i (e.g., fold 0):
i = 0
test_pmcs = splits[splits["fold"] == i]["pmcid"]
train_pmcs = splits[splits["fold"] != i]["pmcid"]

train_df = full_data[full_data["pmcid"].isin(train_pmcs)]
test_df = full_data[full_data["pmcid"].isin(test_pmcs)]
