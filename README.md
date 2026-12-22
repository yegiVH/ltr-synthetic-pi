# Synthetic customer support texts with PI labels

This project compares two ways of creating small English datasets of customer support tickets and emails with labelled personal information(PI):

- **Method A (templates):** fake values are put into 12 handwritten templates
- **Method B (LLM):** Llama 3.1 writes a text with the same fake values  


All personal information is generated with Faker. The texts are not about real people.  
Course project in LT2314 Language Technology Resources, University of Gothenburg, 2026.  

## Data
- 100 texts per method: `data\method_A.jsonl` and `data/method_B.jsonl`
- Text A001 and text B001 use the same values, and so on
- Labels: NAME, EMAIL, PHONE, ADDRESS, CITY, ORGANIZATIOIN, DATE  

Each line is one text in JSON format. The most important fields are:

| Field | Meaning |  
| --- | --- |
| `id` | A001-A100 or B001-B100 |
| `type` | ticket or email |
| `values` | the fake values the text should contain |
| `text` | the text |
| `labels` | `[start, end, label]`, the end position is not included |
| `problems` | only in B: values that are missing or changed |  

The files ending in `_n20`are from the first test with 10 texts. The `_test` files are from tests of other prompts.  


## Folders  
- `src\`: codes
- `data\`: profiles and generated text
- `results\` : output from the checks of the Presidio
- `notes\` : evaluation plan, prompt versions and reading notes  


## How to run
I will add this later



## Setup  
| Tool | Version |
| --- | --- |
| Python | 3.9, 3.12 (Presidio) |
| Faker | |
| Ollama | 0.40.21 |
| Model | `llama3.1:latest`, ID `46e0c10c039e`, temperature 0.7, seed : text number |
| presidio-analyzer | 2.2.366 |  
| spaCy | 3.7.6, with `en_core_web_lg` 3.7.1 |