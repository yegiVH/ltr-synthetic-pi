import json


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
            
            

records_A = load_file("/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/data/method_A.jsonl")
records_B = load_file("/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/data/method_B.jsonl")

pos_errors_A = pos_check(records_A)
pos_errors_B = pos_check(records_B)

correct_A, missing_A, changed_A = val_check(records_A)
correct_B, missing_B, changed_B = val_check(records_B)

ov_check_A = overlap_check(records_A)
ov_check_B = overlap_check(records_B)


print("Position Errors:")
print("A :", pos_errors_A)
print("B :", pos_errors_B)

print("Correct:")
print("A :", correct_A)
print("B :", correct_B)

print("Missing:")
print("A :", missing_A)
print("B :", missing_B)


print("changed:")
print("A :", changed_A)
print("B :", changed_B)

print("Overlaps:")
print("A :", ov_check_A)
print("B :", ov_check_B)