from presidio_analyzer import AnalyzerEngine
from presidio_analyzer.nlp_engine import NlpEngineProvider


entities = ["PERSON", "EMAIL_ADDRESS", "PHONE_NUMBER", "LOCATION", "DATE_TIME", "ORGANIZATION"]

config = {
    "nlp_engine_name" : "spacy",
    "models" : [{"lang_code": "en", "model_name": "en_core_web_lg"}],
    "ner_model_configuration": {"labels_to_ignore" : ["CARDINAL", "ORDINAL", "QUANTITY", "MONEY", "PERCENT", "PRODUCT", "EVENT", "WORK_OF_ART", "LAW", "LANGUAGE"]},
    
}

provider = NlpEngineProvider(nlp_configuration=config)
engine = provider.create_engine()
analyzer = AnalyzerEngine(nlp_engine=engine, supported_languages=["en"])

text = "Hello, my name is Jennifer Miller and I work at Parker Logistics. My order was sent to 482 Oak Street, Denver on December 19, 2026, but it never arrived. You can email me at jennifer.miller@example.com or call me at 303-555-0147."

results = analyzer.analyze(text=text, language="en", entities=entities)

print(analyzer.get_supported_entities()) # which types Presidio knows
print("text:", text)
for r in results:
    print(r.entity_type, r.start, r.end, round(r.score, 2), "->", text[r.start:r.end])