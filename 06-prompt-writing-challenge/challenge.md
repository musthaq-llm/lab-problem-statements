# Lab 06 challenge: 25 business questions

SAMPLE challenge for classroom practice. The company and all data are fictional.

## Scenario

You are the data analyst for **Sample Retail**, a company that sells stationery, bags, electronics accessories and kitchen items in five cities. Its financial year FY2026 runs from 1 April 2025 to 31 March 2026. The sales workbook has three files:

| File | What it contains |
|---|---|
| `data/orders.csv` | One row per order: date, customer, product, quantity, price, discount, revenue and channel (Online or Store) |
| `data/products.csv` | Product name, category, unit price and unit cost |
| `data/customers.csv` | Customer city, segment (Retail or Business) and join date |

Quarters: Q1 = April to June, Q2 = July to September, Q3 = October to December, Q4 = January to March. All amounts are in INR.

## How to answer

For each question:

1. Read the question and the technique you must use (see Lab 5, `prompts/techniques.md`).
2. Write your own prompt using that technique. Attach the files you need with `@`, for example `@data/orders.csv`.
3. Run it in a fresh Claude Code session.
4. Check the answer against the data, then compare your prompt with the answer key from your instructor.

## Questions

| # | Technique | Question |
|---|---|---|
| 1 | Zero-shot | What was the total revenue in FY2026? |
| 2 | Zero-shot | Which product sold the most units? |
| 3 | Zero-shot | How many orders were placed online, and how many in a store? |
| 4 | Few-shot | What was the revenue in each quarter? |
| 5 | Few-shot | Who are the top three customers by revenue? |
| 6 | Chain-of-thought | Which month had the biggest increase in revenue compared with the month before? |
| 7 | Chain-of-thought | What was the gross profit of each category, and which category has the highest gross margin? |
| 8 | Self-consistency | Which city is the most important for the business? |
| 9 | Self-consistency | Is the Business segment more valuable than the Retail segment? |
| 10 | Generated knowledge | A loyal customer is one with 15 or more orders. How many loyal customers does the company have? |
| 11 | Generated knowledge | Which three products should the company stock more of next year, based on unit growth from Apr–Sep to Oct–Mar? |
| 12 | Prompt chaining | Is the share of online revenue growing from quarter to quarter? |
| 13 | Prompt chaining | Which product has the highest average discount, and how much revenue did it bring? |
| 14 | Tree of thoughts | Which product should the company consider removing from its range? |
| 15 | Tree of thoughts | In which city should the company open its next store? |
| 16 | Retrieval-augmented | How much revenue did Power Banks bring in Q3, and from how many orders? |
| 17 | Retrieval-augmented | Which was the largest single order by revenue? |
| 18 | Retrieval-augmented | How many orders had a 15% discount? |
| 19 | Automatic prompt engineer | Which city's revenue is falling? Compare Apr–Sep with Oct–Mar. |
| 20 | Automatic prompt engineer | Summarise the year in five bullet points for the CEO. |
| 21 | Active prompting | How did we do in the festival season? |
| 22 | Active prompting | Which customers should we call back? |
| 23 | Directional stimulus | Why did revenue rise from Q2 to Q3? |
| 24 | Directional stimulus | Does a bigger discount make customers buy more? |
| 25 | Any technique | Recommend one action for next year, supported by numbers from the data. |
