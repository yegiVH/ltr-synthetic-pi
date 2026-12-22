import json
import csv
import random
    
def load_file(file_path):
    records = []
    with open(file_path, encoding="utf-8") as f:
        for line in f:
            records.append(json.loads(line))
            
    return records
            
            
records_A = load_file("/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/data/method_A.jsonl")
records_B = load_file("/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/data/method_B.jsonl")

random.seed(42)
picked = random.sample(range(100), 30) # so we pick 30 numbers from 0 to 99

chosen_records = []
for i in picked:
    chosen_records.append(records_A[i])
    chosen_records.append(records_B[i])   
    
random.shuffle(chosen_records)


with open("/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/results/rating_sheet.csv", "w", encoding="utf-8-sig", newline="") as f1, open("/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/results/rating_key.csv", "w", encoding="utf-8-sig", newline= "" ) as f2:
    sheet_w = csv.writer(f1)
    rating_w = csv.writer(f2)
    
    sheet_w.writerow(["number", "type", "text", "naturalness", "wrong_meaning", "invented_info"])
    rating_w.writerow(["number", "id"])
    
    
    for index, record in enumerate(chosen_records, start=1):
        sheet_w.writerow([index, record["type"], record["text"], "", "", ""])
        rating_w.writerow([index, record["id"]])