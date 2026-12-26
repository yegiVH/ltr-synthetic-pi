import json 

def load_file(file_path):
    records = []
    with open(file_path, encoding="utf-8") as f:
        for line in f:
            records.append(json.loads(line))
            
    return records


records = load_file("/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/data/method_B.jsonl")

for record in records: 
    if "MALL001" in record["text"] or "order number 3455" in record["text"]:
        print(record["id"], record["values"], record["text"])