# Error analysis: examples

| Text | My label | Presidio said | Error type | Why this may have happened |
|---|---|---|---|---|
| A004 | ADDRESS: 570 Sarah Wells | PERSON: Sarah Wells | wrong type | Sarah Wells looks like a first name and a surname, and there is no word like "Street" |
| A040 | CITY: Garciamouth | PERSON: Garciamouth | wrong type | The city is made up, and it starts with a real surname (Garcia) |
| A026 | ORGANIZATION: Reed-Arnold | nothing (but correct in B026) | not found | The context probably matters, because the same name was found in B026 in another sentence |
| A015 | PHONE: +1-348-473-4714x3455 | nothing | not found | The number is not a valid US number. All 8 missed numbers are invalid, and Presidio found all 26 valid ones |
| A005 | ORGANIZATION: Zimmerman Inc | ORGANIZATION: Zimmerman Inc. | wrong borders | "Inc." is often written with a full stop, so Presidio probably took it as part of the name. With exact matching, this counts as a miss |
| A011 | no label | DATE_TIME: morning | false alarm | "Morning" is also a time of day, and DATE_TIME includes times |
| B057 | no label | PERSON: Gilbert Brenda | invented by the LLM | The LLM probably took the name from the email address gilbertbrenda@example.org. Presidio was right to mark it |


---
# My Hypothesis
 
1. **LLM texts have more label errors than template texts**
- confirmed
    - method A : 341 of 341 values correct
    - method B : 322 of 34

2. **LLM texts are more vaired**
- Mostly confirmed
    - Word pairs: 
        - B.493
        - A.425
    - Single words:
        - A.264
        - B.252
    - and with fake values masked B is higher in both

3. **LLM texts are more natural**
- Rejected
    - average rating
        - A 3.0
        - B 1.9

4. **Presidio finds PI less well in LLM texts**
- Rejected
    - almost no difference
        - Recall
            - A.78
            - B.77
        - F1
            - A.78
            - B.79

5. **Made-up cities are found less well than other PI**
-Partly confirmed
    - CITY recall
        - A.64
        - B.57
    - ADDRESS is lower in both and ORGANIZATION (.55) in A