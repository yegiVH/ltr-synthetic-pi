# Rating results

30 texts per method, scale 1-3.

| | A | B |
| --- | --- | --- |
| Average naturalness | 3.0 | 1.9 |
| Wrong meaning | 0 | 5 |
| Invented info | 0 | 2 |

## Invented information (method B, 2 out 30 rated texts)

- **B015:** "order number 3455" was not given. It is the same as the phone extesion. The given name, Sean Moore, is missing also.
- **B078:** "order #MALL001" was not given. It was probably made from the city name, South Mallory.
- In both cases, the LLM added an order number that that has no label.  


## Examples: method A
### Good
- **A095** (no. 49): "Good morning, We at Miller-Orr have not received the
  package that was supposed to arrive at 380 Cardenas Manor Suite 937 in Lake
  Mauriceside. Could you check the status? Best, Darlene Hughes"

- **A087** (no. 35): "Wrong item received. I ordered a blue jacket on October
  28, 2026 but got a red one. You can reach me on 404.342.0678x83171. Thanks,
  Mary Murphy"

### Bad (same template)
- **A018** (no. 21): "Damaged product – the coffee machine delivered to New
  Deborahtown on March 10, 2026 was broken. Please call Danny Weiss at
  +1-866-731-9314x91905 to arrange a return."

- **A078** (no. 26): "Damaged product – the coffee machine delivered to South
  Mallory on October 11, 2026 was broken. Please call Douglas Chen at
  001-316-884-5775x90175 to arrange a return."
  Why: only the values differ. This template appears 5 times in the 30 texts.

## Examples: method B
### Good
- **B030** (no. 29): "I am writing to express my concern about the delayed
  delivery of my package, which was supposed to be delivered to East David on
  October 12, 2026, and I can be reached at 7478095214. James King"

- **B058** (no. 6): "I'm writing to express my concern about my recent purchase
  from your company. The product arrived on July 23, 2026, and I noticed it had
  a manufacturing defect. My phone number is (640)904-9915, and I can be
  reached at osbornrandy@example.com. Robert Monroe"

### Bad
- **B018** (no. 1, wrong meaning): "I'm writing from New Deborahtown on March
  10, 2026, and I'm having issues with my recent delivery, which I paid for
  with my phone +1-866-731-9314x91905."

- **B015** (no. 24, invented number): "I'm writing to inform you that my order
  number 3455 on April 23, 2026, has still not arrived, and I'm trying to reach
  you at +1-348-473-4714x3455."

- **B089** (no. 8, stiff): "I am writing from the Johnston Group located at 593
  Craig Shoals Apt. 480, and I am James Wilkerson, reachable at
  (757)587-5985x6420, and I need assistance with my order."
