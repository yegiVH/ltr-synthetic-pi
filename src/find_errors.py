# shows which one of mistakes was that presidio made and also what Presidio did instead
import json
import csv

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

def compare(labels, predictions): # like the one I had in evaluate.py, it takes one text and groups them into three groups
    correct = []
    missed = []
    extra = []
    remaining = []
    
    for start, end, pred_type, score in predictions:
        remaining.append([start, end, pred_type]) # so all presidio predictions for now are in remaining
        
    for start, end, label in labels:
        target = [start, end, TO_PRESIDIO[label]]
        if target in remaining: # it means it is right (cuz it was also in the predictions)
            correct.append(label)
            remaining.remove(target)
        else:
            missed.append([start, end, label])
    
    extra = remaining
    
    return correct, missed, extra

def overlaps(start1, end1, start2, end2): # checks if two pieces are in the same place in the text
    return start1 < end2 and start2 < end1


# loading the files (I did it once for method A and then changed the path to method B and saved the output as a text file)
records = load_file("/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/data/method_A.jsonl")
presidio_records = load_file("/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/results/presidio_A_n100.jsonl")

look_up = {} # like in evaluate.py, key is the record's id and prediction is the Presidio's prediction for it
for p_record in presidio_records:
    look_up[p_record["id"]] = p_record["predictions"]

count = 0 # I will put number of total miss in here
for record in records: # my records
    text = record["text"]
    preds = look_up[record["id"]]
    correct, missed, extra = compare(record["labels"], preds)
    
    for start, end, label in missed: # for each missed
        value = text[start: end] 
        context = text[max(0, start - 30): end + 30]
        context = context.replace("\n", " ")
        found_instead = [] # what did Presidio found instead of what it should have found
        for ex_start, ex_end, ex_type in extra:
            if overlaps(start, end, ex_start, ex_end):
                ex_value = text[ex_start: ex_end]
                found_instead.append(ex_type + ":" + ex_value)
        
        print(record["id"], label, value, context, found_instead, sep=" | ")
        count += 1
        
    for ex_start, ex_end, ex_type in extra:
        is_real = False
        for start, end, label in record["labels"]: # I check if any of my labels is in the same place
            if overlaps(ex_start, ex_end, start, end):
                is_real = True 
                
        if not is_real: # if is_real is false -> it means presidio marked sth that I had no label for so it is false alarm
            ex_value = text[ex_start: ex_end]
            ex_context = text[max(0, ex_start - 30): ex_end + 30]
            ex_context = ex_context.replace("\n", " ")
            print("FALSE ALARM", record["id"], ex_type, ex_value, ex_context, sep=" | ")
        
print("Total missed:", count)