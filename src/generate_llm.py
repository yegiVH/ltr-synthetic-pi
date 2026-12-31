# Script makes the Method B
# Input: the 100 records from method A
# Output: 100 texts by the LLM

import ollama 
import json 
import re

# settings
N = 100 # how many records to make
MODEL = "llama3.1:latest"
TEMPERATURE = 0.7

def make_prompt(record):
    n_words = len(record["text"].split()) # num of words in the record
    
    value_lines = ""
    for label, value in record["values"].items():
        value_lines += f"- {label}: {value}\n" # - NAME: William York
        
    rules = ["Every detail in the list above MUST appear in the message, copied exactly character for character.",]
    
    if "NAME" in record["values"]: # if there was a name
        rules.append("Sign the message with the customer's name at the end.")
    else:# cuz I don't want it to invent names
        rules.append("Do not sign the message with any name.")
        
    rules.append("Do not invent any other personal information (no extra names, emails, phone numbers, addresses or dates).")
    rules.append("Use the details naturally inside the sentences. Do not list them as 'LABEL: value'.")
    rules.append("Output only the message itself, with no introduction or explanation.")
    
    rule_lines = ""
    for n, rule in enumerate(rules, start=1):
        rule_lines += f"{n}. {rule}\n"
        
    prompt = (
        f"You are a customer writing to a company's customer support.\n\n"
        f"Customer details:\n"
        f"{value_lines}\n"
        f"Task: Write a short customer support {record['type']} of about {n_words} words.\n"
        f"Rules:\n"
        f"{rule_lines}"
    )
    
    return prompt


def is_changed(text, value):
    text_lower = text.lower()
    values_lower = value.lower()
    if values_lower in text_lower:
        return True # so it has changed
    
    words = value.split()
    for word in words:
        word_clean = word.strip(".,()")
        if len(word_clean) <= 3:
            continue
        if word_clean.lower() in text_lower:
            return True
    
    return False



def find_labels(text, values):
    labels = []
    problems = []
    
    for label, value in values.items():
        safe = re.escape(value) # making a safe version of the value
        matches = list(re.finditer(safe, text)) # all the matches of the value in the text
        
        if matches:
            for m in matches:
                labels.append([m.start(), m.end(), label])
        else:
            if is_changed(text, value):
                type_v = "changed"
            else:
                type_v = "missing"
                
            problems.append({"label": label, "value":value, "type":type_v})
            
    labels.sort()
    
    return labels, problems
    


records = [] # from method A
with open("/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/data/method_A.jsonl", encoding="utf-8") as f:
    for line in f:
        records.append(json.loads(line))
        


records_B = []
for i, record in enumerate(records[:N]):
    prompt = make_prompt(record)
    response = ollama.generate(model= MODEL, prompt=prompt, options={"temperature":TEMPERATURE, "seed":i + 1})
    
    text = response["response"].strip()
    labels, problems = find_labels(text, record["values"])
    
    dic = {
        "id" : f"B{i+1:03d}",
        "method": "llm",
        "type": record["type"],
        "profile_id": record["profile_id"],
        "a_id": record["id"],
        "slots": record["slots"],
        "values": record["values"],
        "text": text,
        "labels": labels,
        "problems": problems,
        "prompt": prompt,
        "seed": i + 1,
    }
    records_B.append(dic)
    print(f"id: {dic['id']}, num of problems: {len(problems)}")
    
    
    
with open("/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/data/method_B.jsonl", "w", encoding="utf-8") as f:
    for r in records_B:
        f.write(json.dumps(r) + "\n")