| what    | measure | how       |
|----------|-----|------------|
| Label quality | % of values included exactly, counts of missing, changed and invented PI  | automatic search plus a manual check |
| Length    | words per text, sentences per text, words per sentence (mean and SD)  | automatic  |
| Variety     | distinct-1/distinct-2 (unique words and word pairs / all of them) on equal/sized samples  | automatic      |
| Naturalness     | 1-3 rating on 20 random texts per method, shuffled with the method hidden, so I don't know which is which while rating  | manual      |
|  Presidio    | precision, recall and F1 per category, exact match and if there was time partial  | automatic      |
| Syntactic variety | unique POS-tag trigrams / all POS-tag trigrams, on equal-sized samples (if I had time) | automatic with spaCy |  


---
## Manual rating 
I rate 60 texts: 30 profiles, each with one text from method A and one from method B. The texts are shuffled and the method is hidden.

### Naturalness
could a real customer have written this text?  

- 1: not natural: so clearly strange or hard to understand. A real customer would probably not write this.  
- 2: partly natural: understandable, but something is odd
- 3: a real customer could have written it.  


### Wrong meaning (yes/no)
Yes if at least one value is used as the wrong kind of thing, like city used as a person's name, or the customer's own name used for someone else.  

### Invented info (yes/no) 
Yes if the text seems to contain personal information that was not in the given values, e.g. an extra name, phone number or address.

### Rules  
- If I am unsure about a score I will choose the lower one.
- I do not lower the score because a fake value looks unusual, since both methods are using the same values.
