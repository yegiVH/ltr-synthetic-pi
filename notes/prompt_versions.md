v1: 
- change: basic prompt, task + list of values but no role line and no rules
- result: 2/10 values included

v2: 
- change: added role line like "you are a customer" + numbered rules
- reslult: 9/10, but one text copied the list

v3: 
- change: added rule "use the details naturally.. do not list them"
- result: 10/11, but one text had an invented name


v4: 
- change: signature rule made conditional(so sign only if NAME is in the record, otherwise "do not sign with any name")
- result: 10/11, with no list copying and no invented names
    - invented tracking number
    - wrong meaning: phone/email described as the company's
    - DATE missing

v5: 
- change : added "of about {n_words} words" (word count of the paired A text), removed the sentence count
- result : 10/11, added the length rule:lengths within +8-25%, Date missing