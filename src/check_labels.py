import json
import csv
from collections import Counter

def load_file(file_path):
    records = []
    with open(file_path, encoding="utf-8") as f:
        for line in f:
            records.append(json.loads(line))
            
    return records
            
            
def pos_check(records):
    count_errors = 0
    for record in records:
        for start, end, label in record["labels"]:
            if record["text"][start:end] != record["values"][label]:
                print(record["id"], record["text"][start:end], record["values"][label])
                count_errors += 1
                
    return count_errors
                

def val_check(records):
    correct = 0
    missing = 0
    changed = 0
    
    for record in records:
        label_names = [label for start, end, label in record["labels"]]
        for label, value in record["values"].items():
            if label in label_names:
                correct += 1
        
        if record["method"] == "llm":
            for problem in record["problems"]:
                if problem["type"] == "changed":
                    changed += 1
                elif problem["type"] == "missing":
                    missing += 1
                    
    return correct, missing, changed


def overlap_check(records):
    count_ov = 0
    for record in records:
        labels = record["labels"]
        for i in range(len(labels) - 1):
            if labels[i + 1][0] < labels[i][1]:
                print(record["id"])
                count_ov += 1
                
    return count_ov
            
            

methods = [("A", "/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/data/method_A.jsonl"), ("B", "/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/data/method_B.jsonl")]

with open("/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/results/label_check.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Number of records", "position errors", "Corrects", "Missing", "Changed", "Overlap"])
    for name, path in methods:
        records  = load_file(path)
        pos_error = pos_check(records)
        correct, missing, changed = val_check(records)
        ov_errors = overlap_check(records)
        writer.writerow([name, len(records), pos_error, correct, missing, changed, ov_errors])
        


records_B = load_file("/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/data/method_B.jsonl")
counter = Counter()

for record in records_B:
    for problem in record["problems"]:
        print(record["id"], problem["label"], problem["type"])
        counter[problem["label"]] += 1
        
print(counter)