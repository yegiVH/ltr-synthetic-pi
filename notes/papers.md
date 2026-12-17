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