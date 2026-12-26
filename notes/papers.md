# 1. Long et al. (2024) – On LLMs-Driven Synthetic Data Generation, Curation, and Evaluation: A Survey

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
# 2. Yu et al. (2023) – Large Language Model as Attributed Training Data Generator: A Tale of Diversity and Bias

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
# 3. Pilán et al. (2022) - The Text Anonymization Benchmark (TAB): A Dedicated Corpus and Evaluation Framework for Text Anonymization

## Main idea
- There was no good benchmark for testing anonymization tools so they made TAB which has 1,268 English court cases with personal information marked by humans.
- They also propose better evaluation metrics and test Presidio on the corpus

## Key terms
- direct identifier: identifies a person alone
- quasi-identifier: identifies a person only in combination with others (city, employer, dates)


## privacy vs. utility
- anonymization is a trade-off: hide enough to protect the person, but keep the text useful
- fixed categories can hide
  - too little : unusual clues that are not on any list
  - too much : harmless dates and places


## Evaluation
- Recall = privacy : how much personal information was found
- Precision = utility : how much was masked without need
- Recall matters more, so some researchers use F2 instead of F1
- Report direct and quasi-identifiers separately: missing a name is worse than missing a date
- Entity-level recall : an entity is protected only if all its mentions are masked
- Several solutions can be correct, so they compare with several annotators

## Results
- Presidio missed all court case numbers
- Turning on organizations raised recall a little but lowers precision a lot
- a model fine-tuned on TAB did better

## error types
- Missed : not found at all
- Under-masking : only part of it found
- Spurious : something marked that should not be
- Over-masking : more marked than needed

## limitations
- Human annotation is slow and partly subjective
- does not cover all types of personal information

## to my project
- I test detection of 7 fixed categories, so it is de-identification, not anonymization
- direct: NAME, EMAIL, PHONE, ADDRESS. 
- quasi: CITY, ORGANIZATION, DATE

## paper
- Introduction: lack of annotated data for testing anonymization tools
- Methods: precision, recall and F1 per category, direct vs. quasi
- Results / error analysis : the four error types
- Discussion : my texts have no indirect clues

---
# 4. Volodina et al.(2025): Towards Shared Standards for Pseudonymization of Research Data  


## Main idea
- Researchers hide personal information in texts in different ways, so their results are hard to compare.
- The authors suggest common standards for how to label, replace the text

## key terms
- PII: information that can identify a person, directly, indirectly or in combination
- Pseudonymization: PII is replaced with substitutes, the person can only be identified again with extra information (a key) that is kept separately.
- Anonymous data: there is no key, and re-identification is not possible


## three steps
1. Detect a personal information
2. label it
3. replace is with a pseudonym


## what they suggest
- a shared tagset
  - many detailed or only one personal tag
    - one tag : may make automatic detection easier
    - many tags : help when choosing a good replacement
- Test the effects on research: changing first name in learner essays showed no clear effect on assessment
- Testing re-identification: can someone still find out who the person is?  
- Customizable pseudonymization: different versions for different users


## to my project
- they are critical of synthetic data for testing, and I use it to test Presidio. My goal is to compare two ways of creating data, not to show how well Presidio works on real emails.

## paper
- Introduction: definitions, and why data that can be shared is needed
- methods: I only test detection and labelling
- Discussion: the limits of synthetic data, one tag vs. many tags

---

# 5. Eder et al. (2019):De-identification of Emails

## Main idea
- the authors want to share real emails without showing private information
- They replace the personal information with realistic fake values and test the result
- Data: 1390 donated German emails

## Key terms
- surrogate: the fake value that replaces the real one

## Method
1. chose categories: persons, organizations, dates, cities, streets, emails, phone numbers, passwords, ...
2. Three annotators marke them by hand
3. Replaced them
  - phone numbers and emails: random digits and letters
  - names, cities, streets: from lists
  - dates: moved by a random number of days
  - the same person gets the same fake name in the whole text

## Results 
- Human rating (1-5): grammar  4.9, meaning 4.73
- Most meaning problems came from organizations
- a system trained on fake values works much worse on real emails
- Organizations, cities and streets were difficult categories

## my project
- same text type as them (emails), and most of my 7 catogories are also in their list
- CITY and ADDRESS were also difficult for Presidio in my first 20 texts

## paper
- Related work*: one of the closest studies, because it is about emails
- methods: support for my categories and for rating by hand
- Discussion: results on synthetic data may not be the same on real emails


---
# Li et al. (2016) : A Diversity-Promoting Objective Function for Neural Conversation Models

## Main idea  
Chat models often give the same safe answers, such as "I don't know". They choose the most likely answer, and general answers fit almost every question. The authors use Maximum Mutual Information (MMI), so that the answer also has to fit the specific question.

## How they measure variety
- distinct-1 = number of different words / total number of generated words
- distinct-2 = number of different word pairs / total number of generated words
- They divide the total so that long sentences are not favoured.  
- They also use BLEU (similarity to human answer) and human judges.  

## results
- Twitter data: MMI-bidi is more varied than the baseline and has higher BLUE score  
- SMT is more varied than MMI-bidi, but has the lowest BLEU, and human judges preferred MMI-bidi. More variety does not always mean better text.  
- Human rating: 5 judges compared pairs of answers. 7 judges scored single MMI-bidi answers from 1 to 5.  

## my project
- I use distinct-1 and distinct-2 to compare the variety of methods A and B.
- I look at variety together with naturalness and label quality.

---
# Zhu et al. (2018): Texygen: A Benchmarking Platform for Text Generation Models

## Main idea  
Texygen is an open platform with text generation models and evaluation measures. The aim is to make comparisons  fairer and easier to reproduce.  


## Problems they describe  
- no single measure is enough, so several are needed.  
- Code is not always shared, so results are hard to reproduce.
- There is a trade-off between the quality and the variety of the texts.  

## Self-BLEU  
- Each generated text is compared with all the other generated texts, and the average BLEU score is calculated.  
- Higher Self-BLEU means less variety
- Mode collapse : the model produces almost the same text again and again.  

## Results
- LeakGAN has the highest BLEU-2 to BLEU-4 on the training data, but also the highest Self-BLEU, so its text are less varied. 


## my project
- I am going to use distinct-n for variety. Self-BLEU is another option and I will think about using it.

---