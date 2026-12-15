import ollama 
import json 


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