# Long et al. (2024) – On LLMs-Driven Synthetic Data Generation, Curation, and Evaluation: A Survey

## Main idea
- A survey (no own experiments) that organizes the field into three stages:
  **generation → curation → evaluation**
- Two requirements for good synthetic data: **faithfulness** and **diversity**

## Preliminaries

### Problem definition
- Generation is written as D_gen ← M_p(T, D_sup):
  model M + prompt p + task T + supporting data D_sup → generated data D_gen
- **Data augmentation:** give the LLM a little starting material and ask it to make more data from it
- **Annotation:** the LLM labels data instead of writing it (a special case)

### Requirements of the generated data
- **Faithfulness:** is the data correct?
  - makes sense: grammar is right, logic holds, labels are accurate
  - problem: LLMs make things up
    - hallucination
    - fat-tailed knowledge distribution: the model knows common things well but rare things poorly
- **Diversity:** are the examples different from each other?
  - variation in length, topic and style
  - problem: uncontrolled LLM output tends to be monotonous

## Data generation
- **Prompt engineering**
  - task specification (e.g. a role: "suppose you are a …")
  - conditional prompting: describe the data you want as condition–value pairs
  - in-context demonstrations (example texts in the prompt)
- **Multi-step generation:** split the work into several steps
- Direct prompting gives repetitive output, even with a high temperature
- Templates with some randomness can increase diversity

## Curation
- LLMs cannot reliably find their own mistakes (confirmation bias)

## Evaluation
- Diversity is measured with vocabulary statistics (vocabulary size, n-gram frequency)

## How it relates to my project
- **Faithfulness** in my project:
  - hallucination → invented PI (e.g. invented name, tracking number)
  - incorrect labels → missing and changed values
  - irrelevant content / logic errors → wrong meaning (e.g. customer's phone called "the support number")
  - rare knowledge → invented Faker cities
- **My evaluation:**
  - Faithfulness
    - label quality (automatic)
    - invented PI and wrong meaning (manual)
    - naturalness (manual)
  - Diversity
    - length, distinct-1/2, POS-trigram diversity
  - Downstream test: Presidio
- Method B = conditional prompting with attribute values

## Use in my paper
- **Introduction:** synthetic data as a response to data scarcity and privacy; the main challenge is
  getting correctness and diversity at the same time
- **Methods:** I evaluate faithfulness and diversity; Method B uses conditional prompting with
  attribute values
- **Discussion:** repetitive LLM output, hallucinated content, why LLMs shouldn't check themselves
  

  

---
# Yu et al. (2023) – Large Language Model as Attributed Training Data Generator: A Tale of Diversity and Bias

## Main idea
- Giving and LLm the same simple prompt every time -> repititive and biased texts
- Varying **attributes** in the prompt like topic, length, style and location gives more diverse and more usefule data

## Key terms
- Attribute dimension: the type of thing you vary like length
- Attribute value: one option like 30 words
- SimpPrompt: simple prompt, only the topic class changes
- AttrPrompt: the same prompt + attributes, with a random combination for each text
- God: the real data

## Method
- Four topic calssification datasets
- chossing attributes: chatgpt suggests them, humans select the good ones
- Filtering(CAF) : remove values that fit several classes, to keep the labels clear
- Generation: chatgpt writes the texts
- Evaluation: 
  - indirect: train a classifier (mainly BERT) on the generated data, test it on real texts
  - direct: vocabulary size, similarity between texts, n-gram frequency, bias


## Results
- AttrPrompt beats SimPrompt by about 6-10 points
- Diversity: better than SimPrompt, but less than the real data
- Bias: about 68% of the SimPrompt news was set in North America, 0.69 in Africa
- Varying the values across texts works better than using the same values every time
- AttrPrompt mathces SimPrompt with only 5% of the cost
- raising temperature barely helped SimPrompt

## Limitations
- mostly text classification
- needds human effort to choose attributes
- hallucination: the text can sound right but be wrong

## to my project
- my v5 prompt is close to SimPrompt: it gives no topic
- my length rule works like an attribute
- they measure diversity with vocabulary and n-grams
  

## Use in my paper
- Introduction: simple prompts give reetitive and biased data
- Methods: reason for controlling length in the prompt (and topic possibly)
- Discussioin : a possible explanation for why my method B is repetitive

---
