# Answer Engine Research: AI prompt pack

From Brandella Journal, free to use. Full guide: https://brandella.in/resources/seo-aeo-assets/answer-engine-research/

Replace the parts in [square brackets] before you paste a prompt into ChatGPT, Claude or Gemini. Always check the output against real data.

## 1. Extract questions from customer notes

```
Here are raw notes from sales calls, support tickets or chats: [paste]. List every question a customer asked or implied.
Keep their exact words. One question per line. Do not add questions that are not in the notes.
```

## 2. Pull questions from a forum thread

```
Here is a forum or Reddit thread about [topic]: [paste]. List the questions people ask in it, in their words, and add
one line of context for each (who is asking and why).
```

## 3. Find questions in Search Console queries

```
Here are queries from my Search Console Performance report with impressions: [paste]. Keep only the ones that are
questions or clearly imply one. Rewrite each as the full question a person would ask an AI assistant.
```

## 4. Turn Bing grounding queries into questions

```
Here are grounding queries from the AI Performance report in Bing Webmaster Tools: [paste]. Group them by the question
behind them and write that question in plain words. Mark which ones look like sub questions of a bigger question.
```

## 5. Remove duplicates

```
Here is my question list: [paste]. Group questions that mean the same thing. For each group, pick the most natural wording
as the main question and list the others as variants.
```

## 6. Assign clusters and types

```
Assign each question to one of my clusters: [list clusters], and one type: What is, How to, Best or which, Compare, Cost,
Is it or should I, Problem or policy, When or how long, Local. Return a table.
```

## 7. Long conversational versions

```
People ask AI assistants long questions with their situation attached. For each short question below, write 3 realistic
versions of 20 to 40 words with a real constraint (budget, experience, time, location): [paste].
```

## 8. Likely sub questions (fan out)

```
For the question "[question]", list 6 sub questions an AI answer engine would probably research to give a complete answer.
Mark each as a fact, a comparison, a cost, a how to or a safety question. These are guesses for me to check.
```

## 9. Read what an AI answer covers

```
Here is an AI answer to "[question]": [paste]. List the sub topics it covers as headings, the kinds of sources it cites,
and whether it names brands or companies. Do not judge accuracy.
```

## 10. Compare my page with the AI answer

```
Here is the AI answer to "[question]": [paste]. Here is my page: [paste]. Which sub questions does the AI answer cover that
my page does not? Which useful facts from my own experience does my page have that the AI answer lacks?
```

## 11. Pick the best answer format

```
For each question below, suggest the best answer format (definition, steps, list with criteria, comparison table, price
table, direct yes or no, situations, direct number) and why, in one line: [paste].
```

## 12. Draft a direct answer block

```
Write the opening answer for "[question]" for our page about [topic]. First sentence answers directly. Then 2 or 3 short
sentences with the key conditions. Use only these facts: [paste facts]. Mark anything I must verify.
```

## 13. Write a comparison table

```
Build a comparison table for "[question]" using only these facts: [paste]. Rows are options, columns are the criteria
buyers care about. Add a one line verdict for each type of reader.
```

## 14. Find the proof only we have

```
We are [business]. For the question "[question]", list the kinds of first hand proof we could add that a generic page cannot:
numbers from our own work, photos, examples, quotes from our team, mistakes we see often.
```

## 15. Score the evidence

```
Here are my sightings for one question, with sources: [paste]. Is this real, repeated demand or a one off? What other
places should I check before I write about it?
```

## 16. Monthly change summary

```
Here are last month's and this month's Question Bank exports: [paste]. List new questions, questions with many new
sightings, clusters that grew and questions that disappeared.
```

## 17. Report for a manager

```
Write a short update for my manager. Data: [paste Dashboard numbers and the top 10 questions]. Explain what people ask,
where we have gaps, what we published and what worked. No jargon.
```

## 18. Workflow 1 of 5: brief the assistant

```
You are my answer engine research assistant. Business: [business]. Audience: [audience]. Country: [country].
Clusters: [list]. Rules: keep people's exact words, never invent questions or facts, mark guesses clearly.
Confirm, then wait for the next step.
```

## 19. Workflow 2 of 5: extract questions

```
Here is raw material (notes, tickets, threads, query exports): [paste]. Extract every question in the original words.
Return a table: Wording, Source, One line of context.
```

## 20. Workflow 3 of 5: group and type

```
Group the questions above that mean the same thing. For each group give: main question, variants, cluster from my list,
question type (What is, How to, Best or which, Compare, Cost, Is it or should I, Problem or policy, When or how long, Local).
```

## 21. Workflow 4 of 5: sub questions

```
For the 5 groups with the most variants, suggest 4 sub questions each that an AI answer would likely explore.
Label all of them as guesses to verify.
```

## 22. Workflow 5 of 5: rows to paste

```
Turn the results into two tab separated tables. Question Bank: Question ID, Question, Topic cluster, Question type.
Fan-out Map: Main question ID, Sub question, Where you saw it (use "Team guess"). Start IDs at [next ID].
```
