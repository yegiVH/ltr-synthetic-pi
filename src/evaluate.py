import json
from collections import Counter

TO_PRESIDIO = { # key is my label and value is presidio
    "NAME" : "PERSON",
    "EMAIL" : "EMAIL_ADDRESS",
    "PHONE" : "PHONE_NUMBER",
    "DATE" : "DATE_TIME",
    "ORGANIZATION" : "ORGANIZATION",
    "CITY" : "LOCATION",
    "ADDRESS" : "LOCATION",
}

def load_file(file_path):
    records = []
    with open(file_path, encoding="utf-8") as f:
        for line in f:
            records.append(json.loads(line))
            
    return records

def compare(labels, predictions):
    correct = []
    missed = []
    extra = []
    remaining = []
    
    for start, end, pred_type, score in predictions:
        remaining.append([start, end, pred_type]) # so all presidio predictions are in remaining
        
    for start, end, label in labels:
        target = [start, end, TO_PRESIDIO[label]]
        if target in remaining: # it means it is right (cuz it was also in the predictions)
            correct.append(label)
            remaining.remove(target)
        else:
            missed.append(label)
    
    extra = remaining
    return correct, missed, extra
  
    
def score_files(text_path, presidio_path):
    all_correct = []
    all_missed = [] 
    all_extra = [] 
    
    records = load_file(text_path)
    presidio_records = load_file(presidio_path)
    
    look_up = {}
    for p_record in presidio_records:
        look_up[p_record["id"]] = p_record["predictions"]
        
    # compare all the text
    for record in records:
        preds = look_up[record["id"]]
        correct, missed, extra = compare(record["labels"], preds)
        all_correct.extend(correct)
        all_missed.extend(missed)
        all_extra.extend(extra)
    
    return all_correct, all_missed, all_extra


def get_scores(correct, missed, extra):
    
    if (correct + extra) > 0:
        precision = correct / (correct + extra)
    else:
        precision = 0
    
    if (correct + missed) > 0:
        recall = correct / (correct + missed)
    else:
        recall = 0
    
    if (precision + recall) > 0:
        f1 = 2*precision*recall / (precision + recall)
    else: 
        f1 = 0
    
    return precision, recall, f1

def scores_per_type(all_correct, all_missed, all_extra):
    correct_types = [TO_PRESIDIO[corr] for corr in all_correct]
    missed_types = [TO_PRESIDIO[miss] for miss in all_missed]
    extra_types = [extra[2] for extra in all_extra]
    
    counter_cor = Counter(correct_types)
    counter_mis = Counter(missed_types)
    counter_ex = Counter(extra_types)
    
    results = {}
    for pi_type in sorted(set(TO_PRESIDIO.values())):
        results[pi_type] = get_scores(counter_cor[pi_type], counter_mis[pi_type], counter_ex[pi_type])
        
    return results

def recall_per_label(all_correct, all_missed):
    counter_cor = Counter(all_correct)
    counter_mis = Counter(all_missed)
    
    results = {}
    for label in TO_PRESIDIO:
        num_cor = counter_cor[label]
        num_missed = counter_mis[label]
        
        _, recall, _ = get_scores(num_cor, num_missed, 0)
        results[label] = recall
        
    return results

all_correct_a, all_missed_a, all_extra_a = score_files("/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/data/method_A_n20.jsonl", "/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/results/presidio_A_n20.jsonl")
all_correct_b, all_missed_b, all_extra_b = score_files("/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/data/method_B_n20.jsonl", "/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/results/presidio_B_n20.jsonl")


all_extra_a_types = [extra[2] for extra in all_extra_a]
counter_correct_a = Counter(all_correct_a)
counter_missed_a = Counter(all_missed_a)
counter_extra_a = Counter(all_extra_a_types)
results_a = scores_per_type(all_correct_a, all_missed_a, all_extra_a)
recall_per_label_a = recall_per_label(all_correct_a, all_missed_a)

all_extra_b_types = [extra[2] for extra in all_extra_b]
counter_correct_b = Counter(all_correct_b)
counter_missed_b = Counter(all_missed_b)
counter_extra_b = Counter(all_extra_b_types)
results_b = scores_per_type(all_correct_b, all_missed_b, all_extra_b)
recall_per_label_b = recall_per_label(all_correct_b, all_missed_b)

print("--- Method A ---")
print("Number of corrects:", len(all_correct_a))
print("Number of misses:", len(all_missed_a))
print("Number of extras:", len(all_extra_a))
print("Correct:", counter_correct_a)
print("Missed:", counter_missed_a)
print("Extra:", counter_extra_a)
print("Overall scores: ", get_scores(len(all_correct_a), len(all_missed_a), len(all_extra_a)))
print("..............")
for pi_type, scores in results_a.items():
    print(pi_type, scores)
print("recall per label.........")
for label, score in recall_per_label_a.items():
    print(label, score)


print("--- Method B ---")
print("Number of corrects:", len(all_correct_b))
print("Number of misses:", len(all_missed_b))
print("Number of extras:", len(all_extra_b))
print("Correct:", counter_correct_b)
print("Missed:", counter_missed_b)
print("Extra:", counter_extra_b)
print("Overall scores: ", get_scores(len(all_correct_b), len(all_missed_b), len(all_extra_b)))
print("..............")
for pi_type, scores in results_b.items():
    print(pi_type, scores)
print("recall per label.........")
for label, score in recall_per_label_b.items():
    print(label, score)





