from presidio_analyzer import AnalyzerEngine
from presidio_analyzer.nlp_engine import NlpEngineProvider
import json 

def load_file(file_path):
    records = []
    with open(file_path, encoding="utf-8") as f:
        for line in f:
            records.append(json.loads(line))
            
    return records


def run_on_file(in_path, out_path):
    records = load_file(in_path)
    total = 0
    with open(out_path, "w", encoding="utf-8") as f:
        for record in records:
            results = analyzer.analyze(text=record["text"], language="en", entities=entities)
            predictions = []
            for r in results:
                predictions.append([r.start, r.end, r.entity_type, r.score])
            dic = {
                "id": record["id"],
                "method": record["method"],
                "predictions": predictions
            }
            f.write(json.dumps(dic) + "\n")
            total += len(predictions)
    print(out_path, "records:", len(records), "predictions:", total)


entities = ["PERSON", "EMAIL_ADDRESS", "PHONE_NUMBER", "LOCATION", "DATE_TIME", "ORGANIZATION"]
config = {
    "nlp_engine_name" : "spacy",
    "models" : [{"lang_code": "en", "model_name": "en_core_web_lg"}],
    "ner_model_configuration": {"labels_to_ignore" : ["CARDINAL", "ORDINAL", "QUANTITY", "MONEY", "PERCENT", "PRODUCT", "EVENT", "WORK_OF_ART", "LAW", "LANGUAGE"]},
    
}

provider = NlpEngineProvider(nlp_configuration=config)
engine = provider.create_engine()
analyzer = AnalyzerEngine(nlp_engine=engine, supported_languages=["en"])

run_on_file("/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/data/method_A.jsonl", "/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/results/presidio_A_n100.jsonl")
run_on_file("/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/data/method_B.jsonl", "/home/gusvahaye@GU.GU.SE/ltr-synthetic-pi/results/presidio_B_n100.jsonl")