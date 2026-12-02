# Lab 05 prompts: eleven prompting techniques

SAMPLE prompts for classroom practice. Every prompt asks about the same file, `data/quarterly_financials.csv`, so you can compare the answers.

Start a **fresh session** for each technique. Paste the prompt exactly as it is.

## 1. Zero-shot

Ask the question with no examples or extra help.

```
Using @data/quarterly_financials.csv, which quarter performed best?
```

## 2. Few-shot

Show Claude two examples of the answer you want, then ask.

```
Using @data/quarterly_financials.csv, answer in the same format as these examples.

Question: Which month had the most visitors?
Answer: March. Measure: visitors. Value: 12,400. Reason: a festival brought extra visitors.

Question: Which shop had the lowest costs?
Answer: Shop B. Measure: total costs. Value: INR 8.2 lakh. Reason: it pays the lowest rent.

Question: Which quarter performed best?
Answer:
```

## 3. Chain-of-thought

Ask Claude to work step by step before it answers.

```
Using @data/quarterly_financials.csv, which quarter performed best?
Think step by step:
1. Calculate the gross margin, operating margin and net margin for each quarter.
2. Note anything unusual in the costs.
3. Then give your answer and explain it.
```

## 4. Self-consistency

Ask for several separate answers and keep the one most of them agree on.

```
Using @data/quarterly_financials.csv, answer this question three separate times: which quarter performed best?
Answer 1: judge by revenue only.
Answer 2: judge by net profit only.
Answer 3: judge by net profit margin only.
Then give the final answer that most of the three agree on, and say where they disagree.
```

## 5. Generated knowledge

Ask Claude to write down useful facts first, then use them.

```
First, list five things a financial analyst checks to decide whether a quarter went well.
Then use those five things and @data/quarterly_financials.csv to decide which quarter performed best.
```

## 6. Prompt chaining

Split the task into two prompts in the same session. Paste the first prompt, wait for the answer, then paste the second.

```
Using @data/quarterly_financials.csv, make a table with one row for each quarter and these columns: revenue, net profit and net profit margin (%).
```

```
Using only the table you just made, which quarter performed best? Explain in three sentences.
```

## 7. Tree of thoughts

Ask Claude to explore several lines of reasoning and drop the weak ones.

```
Using @data/quarterly_financials.csv, imagine three analysts deciding which quarter performed best.
Each analyst writes one step of their reasoning, then shares it with the group.
After each step, any analyst whose reasoning has a mistake stops.
Continue until the remaining analysts agree, then give the final answer.
```

## 8. Retrieval-augmented

Make Claude use only the facts in the file and show where each fact comes from.

```
Using only the numbers in @data/quarterly_financials.csv, which quarter performed best?
For every number you use, name the row and column it comes from.
If the file does not contain something you need, say so instead of guessing.
```

## 9. Automatic prompt engineer

Ask Claude to write the prompt for you, then use the best one.

```
I want to know which quarter performed best in @data/quarterly_financials.csv.
Write three different prompts I could use to get a clear and well-supported answer.
Choose the best of the three, explain why, and then answer that prompt.
```

## 10. Active prompting

Ask Claude to say what is unclear before it answers. Paste the first prompt, then answer Claude's questions with the second prompt.

```
I want to know which quarter performed best in @data/quarterly_financials.csv.
Before you answer, ask me up to three questions about anything that is unclear in my request. Do not answer yet.
```

```
Judge by net profit margin. Treat the equipment repair as a one-time cost. Keep the answer under 100 words.
```

## 11. Directional stimulus

Give Claude hints that point it toward what matters.

```
Using @data/quarterly_financials.csv, which quarter performed best?
Hints: compare net profit margin, not only revenue. Look at the marketing cost in Q3 and the one-time equipment repair in Q2.
```
