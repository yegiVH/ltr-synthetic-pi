# to see how A and B did in the rating
import csv
from collections import Counter

with open("/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/results/rating_sheet_filled.csv", "r", encoding="utf-8-sig") as f1:
    rows_filled = list(csv.DictReader(f1))
    
with open("/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/results/rating_key.csv", "r", encoding="utf-8-sig") as f2:
    rows_key = list(csv.DictReader(f2))


id_of = {}
for row in rows_key:
    id_of[row["number"]] = row["id"]


scores = {"A" : [], "B": []}
yes_mean = {"A": 0, "B": 0}
yes_invent = {"A": 0, "B": 0}

for r in rows_filled:
    method = id_of[r["number"]][0]
    scores[method].append(int(r["naturalness"]))
    if r["wrong_meaning"] == "yes":
        yes_mean[method] += 1
    if r["invented_info"] == "yes":
        yes_invent[method] += 1
    


for method, method_scores in scores.items():
    print("Method: ", method)
    print("The number of scores:", len(method_scores))
    print("The average:", sum(method_scores) / len(method_scores))
    print(Counter(method_scores))
    print("Number of wrong meanings: ", yes_mean[method])
    print("Number of invented information: ", yes_invent[method])
    print("........................................")