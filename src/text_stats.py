import json
import spacy
import string
import random
import csv

nlp = spacy.load("en_core_web_lg") # for sentence count


def load_file(file_path):
    records = []
    with open(file_path, encoding="utf-8") as f:
        for line in f:
            records.append(json.loads(line))
    return records


def words_per_text(records):
    lengths = []
    for record in records:
        lengths.append(len(record["text"].split()))
    return lengths
            
            
def sent_count(records):
    sents = []
    for record in records:
        doc = nlp(record["text"])
        sents.append(len(list(doc.sents))) 
    return sents


def get_words(text):
    words = []
    for token in text.split():
        cl_token = token.lower().strip(string.punctuation + "–—’‘“”")
        if cl_token:
            words.append(cl_token)
    return words
    
    
def distinct_n(texts):
    all_words = []
    all_pairs = []
    
    for text in texts:
        words = get_words(text)
        all_words.extend(words)
        all_pairs.extend(zip(words, words[1:]))
        
    all_words_unique = set(all_words)
    all_pairs_unique = set(all_pairs)
    
    distinct_1 = len(all_words_unique) / len(all_words)
    distinct_2 = len(all_pairs_unique) / len(all_words)
    
    return distinct_1, distinct_2
          
          
def take_sample(texts, max_words):
    shuffled = texts[:]
    random.shuffle(shuffled)  
    
    new = []
    total = 0
    for text in shuffled:
        if total >= max_words:
             break
         
        new.append(text)
        total += len(get_words(text))
    return new


def average_distinct(texts, max_words):
    random.seed(42)
    all_dis_1 = []
    all_dis_2 = []

    for i in range(100):
        texts_new = take_sample(texts, max_words)
        d1, d2 = distinct_n(texts_new)
        all_dis_1.append(d1)
        all_dis_2.append(d2)
        
    avg_d1 = sum(all_dis_1) / len(all_dis_1)
    avg_d2 = sum(all_dis_2) / len(all_dis_2)
    
    return avg_d1, avg_d2


def mask_text(record):
    text = record["text"]
    for start, end, label in sorted(record["labels"], reverse=True):
        text = text[:start] + "PI_" + label + text[end:]
    
    return text



# first we load the files            
records_A = load_file("/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/data/method_A.jsonl")
records_B = load_file("/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/data/method_B.jsonl")

# getting all the texts for each method
texts_A = [record["text"] for record in records_A]
texts_B = [record["text"] for record in records_B]

# masking the texts to analyze distinct better
masked_A = [mask_text(record) for record in records_A]
masked_B = [mask_text(record) for record in records_B]

# word count
lens_A = words_per_text(records_A)
lens_B = words_per_text(records_B)

# sentence count
sents_A = sent_count(records_A)
sents_B = sent_count(records_B)

# distinct n
avg_d1_A, avg_d2_A = average_distinct(texts_A, 2000)
avg_d1_B, avg_d2_B = average_distinct(texts_B, 2000)

avg_d1_A_mask, avg_d2_A_mask = average_distinct(masked_A, 1500)
avg_d1_B_mask, avg_d2_B_mask = average_distinct(masked_B, 1500)

avg_d1_A_1500, avg_d2_A_1500 = average_distinct(texts_A, 1500)
avg_d1_B_1500, avg_d2_B_1500 = average_distinct(texts_B, 1500)



with open("/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/results/diversity.csv", "w", encoding="utf-8-sig", newline="") as f:
    csv_file = csv.writer(f)
    csv_file.writerow(["Measure", "A", "B"])
    
    csv_file.writerow(["Words per text (mean)", sum(lens_A) / len(lens_A), sum(lens_B) / len(lens_B)])
    csv_file.writerow(["Max length of text", max(lens_A), max(lens_B)])
    csv_file.writerow(["Min length of text", min(lens_A), min(lens_B)])
    csv_file.writerow(["Sentence per text (mean)", sum(sents_A) / len(sents_A), sum(sents_B) / len(sents_B)])
    csv_file.writerow(["Max number of sentence per text", max(sents_A), max(sents_B)])
    csv_file.writerow(["Min number of sentence per text", min(sents_A), min(sents_B)])
    csv_file.writerow(["Words per sentence", sum(lens_A) / sum(sents_A), sum(lens_B) / sum(sents_B)])
    csv_file.writerow(["distinct 1 (2000)", round(avg_d1_A, 3), round(avg_d1_B, 3)])
    csv_file.writerow(["distinct 2 (2000)", round(avg_d2_A, 3), round(avg_d2_B, 3)])
    csv_file.writerow(["distinct 1 masked (1500)", round(avg_d1_A_mask, 3), round(avg_d1_B_mask, 3)])
    csv_file.writerow(["distinct 2 masked (1500)", round(avg_d2_A_mask, 3), round(avg_d2_B_mask, 3)])
    csv_file.writerow(["distinct 1 (1500)", round(avg_d1_A_1500, 3), round(avg_d1_B_1500, 3)])
    csv_file.writerow(["distinct 2 (1500)", round(avg_d2_A_1500, 3), round(avg_d2_B_1500, 3)])




print("----- Method A -----")
print(">> Words per text:")
print("Average: ", sum(lens_A) / len(lens_A))
print("Max: ", max(lens_A))
print("Min: ", min(lens_A))
print(">> Sentence per text:")
print("Average: ", sum(sents_A) / len(sents_A))
print("Max: ", max(sents_A))
print("Min: ", min(sents_A))
print(">> Words per sentence: ", sum(lens_A) / sum(sents_A))
print(">> distinct 1 (2000): ", round(avg_d1_A, 3))
print(">> distinct 2 (2000): ", round(avg_d2_A, 3))
print(">> distinct 1 masked (1500): ", round(avg_d1_A_mask, 3))
print(">> distinct 2 masked (1500): ", round(avg_d2_A_mask, 3))
print(">> distinct 1 (1500): ", round(avg_d1_A_1500, 3))
print(">> distinct 2 (1500): ", round(avg_d2_A_1500, 3))

print("----- Method B -----")
print(">> Words per text:")
print("Average: ", sum(lens_B) / len(lens_B))
print("Max: ", max(lens_B))
print("Min: ", min(lens_B))
print(">> Sentence per text:")
print("Average: ", sum(sents_B) / len(sents_B))
print("Max: ", max(sents_B))
print("Min: ", min(sents_B))
print(">> Words per sentence: ", sum(lens_B) / sum(sents_B))
print(">> distinct 1: (2000)", round(avg_d1_B, 3))
print(">> distinct 2: (2000)", round(avg_d2_B, 3))
print(">> distinct 1 masked (1500): ", round(avg_d1_B_mask, 3))
print(">> distinct 2 masked (1500): ", round(avg_d2_B_mask, 3))
print(">> distinct 1 (1500): ", round(avg_d1_B_1500, 3))
print(">> distinct 2 (1500): ", round(avg_d2_B_1500, 3))

