| what    | measure | how       |
|----------|-----|------------|
| Label quality | % of values included exactly, counts of missing, changed and invented PI  | automatic search plus a manual check |
| Length    | words per text, sentences per text, words per sentence (mean and SD)  | automatic  |
| Variety     | distinct-1/distinct-2 (unique words and word pairs / all of them) on equal/sized samples  | automatic      |
| Naturalness     | 1-3 rating on 20 random texts per method, shuffled with the method hidden, so I don't know which is which while rating  | manual      |
|  Presidio    | precision, recall and F1 per category, exact match and if there was time partial  | automatic      |
| Syntactic variety | unique POS-tag trigrams / all POS-tag trigrams, on equal-sized samples (if I had time) | automatic with spaCy |  


---
