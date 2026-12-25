import csv
from collections import Counter

with open("/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/results/rating_sheet_filled.csv", "r", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))
    
    

types = []
naturalness = []
wrong_meanings = []
inventend_info = []

for row in rows:
    types.append(row["type"])
    naturalness.append(row["naturalness"])
    wrong_meanings.append(row["wrong_meaning"])
    inventend_info.append(row["invented_info"])
    
    
print("Types: \n", Counter(types))
print("Naturalness: \n", Counter(naturalness))
print("Wrong Meanings: \n", Counter(wrong_meanings))
print("Invented Information: \n", Counter(inventend_info))
