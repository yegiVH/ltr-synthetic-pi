import ollama 
import json 
import re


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
        return True
    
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
    


records = []
with open("/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/data/method_A.jsonl", encoding="utf-8") as f:
    for line in f:
        records.append(json.loads(line))
        
for record in records[3:6]:
    prompt = make_prompt(record)
    print("prompt:", prompt)
    response = ollama.generate(model="llama3.1:latest", prompt=prompt)
    print("response:", response["response"])
    print("A words:", len(record["text"].split()), "B words:", len(response["response"].split()))
    print("----")
    
    
test_text = "Hi, I'm Sara from gothenburg. Call me at 555.123.4567, not 555-123-4567.\n\nBest,\nSara"
test_values = {
    "NAME" : "Sara Javadi",
    "CITY" : "Gothenburg",
    "PHONE" : "555.123.4567",
    "DATE" : "16 December",
}

labels, problems = find_labels(text=test_text, values=test_values)
for start, end, label in labels:
    print(label, repr(test_text[start: end]))
    
print(problems)