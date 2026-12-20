

| Presidio      | My label          |
|---------------|---------------------|
| PERSON        | NAME                |
| EMAIL_ADDRESS | EMAIL               |
| PHONE_NUMBER  | PHONE               |
| DATE_TIME     | DATE                |
| ORGANIZATION  | ORGANIZATION        |
| LOCATION      | CITY **or** ADDRESS |


| Label | A(templates) | B(LLM) |
|----------|----------|----------|
| NAME    |     20/20     |     18/18     |
| EMAIL    |    9/9      |     8/8     |
| DATE    |    8/9      |     8/9     |
| PHONE    |    6/9      |    6/9      |
| ORGANIZATION    |    3/6      |     5/6     |
| CITY    |     6/10     |     5/10     |
| ADDRESS    |     0/7     |    0/7      |
| Recall    |     52/70 = 0.74     |    50/67 = 0.75      |
| Precision    |     52 / 71 = 0.73     |     50/68 = 0.74     |


recall = correct finds / all real labels  
- low recall: private information stays visible

precision = correct finds / everything Presidio marked
- low precision : harmless or wrongly labelled text get marked  

Same errors in both : caused by the values
- the same three phone numbers are missed
- no address is found completely
- Briggs, Mcclain and Simmons is split up.
- "Kathrynside" and "Kristopherbury" are marked PERSON.
- most errors come from Faker's values, which both method share. That may be why the scores are so close.
- The sentence around a value sometimes changes the result, but neither method is clearly easier for Presidio.