# Prompt Log — P04: Exam-Preparation Planner

## Prompt Evolution Record
**AI Tool Used:** Google Gemini / ChatGPT  
**Subject Tested:** Database Management System (DBMS)

---

## Version 1: Basic Prompt (First Attempt)

```
Here are topic-wise marks from 5 past DBMS question papers. I have 14 days to prepare. Make a study plan.

ER Model: 10, 10, 5, 10, 5
Relational Model: 10, 5, 10, 10, 10
SQL: 15, 20, 15, 20, 15
Normalization: 15, 15, 20, 15, 15
Transactions: 10, 10, 10, 10, 15
Concurrency Control: 10, 5, 10, 5, 10
File Organization: 5, 10, 5, 5, 5
Recovery: 5, 5, 5, 5, 5
```

### Output Observed:
- Generic timetable without topic ranking
- No structured format
- No personalization for study hours
- Topics listed in random order, not by importance

### Issues Identified:
1. No role assigned to the AI
2. No explicit output format requested
3. No personalization inputs (hours/day, weak topics)
4. Single monolithic prompt — no chaining

---

## Version 2: Added Role + Structure (CLEAR: Concise, Explicit)

### Changes Made:
- Added a **role** ("You are an experienced exam coach")
- Requested **table format** output
- Added **study hours per day**

```
You are an experienced exam preparation coach for engineering students.

I am a 5th semester ISE student preparing for my DBMS exam. I have collected topic-wise marks from 5 previous year question papers:

| Topic              | Paper 1 | Paper 2 | Paper 3 | Paper 4 | Paper 5 | Total |
|--------------------|---------|---------|---------|---------|---------|-------|
| ER Model           | 10      | 10      | 5       | 10      | 5       | 40    |
| Relational Model   | 10      | 5       | 10      | 10      | 10      | 45    |
| SQL                | 15      | 20      | 15      | 20      | 15      | 85    |
| Normalization      | 15      | 15      | 20      | 15      | 15      | 80    |
| Transactions       | 10      | 10      | 10      | 10      | 15      | 55    |
| Concurrency Control| 10      | 5       | 10      | 5       | 10      | 40    |
| File Organization  | 5       | 10      | 5       | 5       | 5       | 30    |
| Recovery           | 5       | 5       | 5       | 5       | 5       | 25    |

Days remaining: 14
Study hours per day: 4

Please:
1. Rank topics by total marks (most important first)
2. Create a day-wise study timetable in table format
```

### Output Observed:
- Topics were ranked correctly
- Timetable was in table format ✓
- But still no revision days
- No personalization for weak/strong topics

### Why This Change:
- **Concise**: Removed unnecessary words from V1
- **Explicit**: Added table format and numbered tasks

---

## Version 3: Added Prompt Chaining (CLEAR: Logical)

### Changes Made:
- Split into **3 chained prompts** instead of one big prompt
- Each prompt builds on the previous output

### Chain 1 — Topic Analysis:
```
You are an expert exam preparation coach.

Analyze the following topic-wise marks data from 5 previous year DBMS question papers. For each topic, calculate:
1. Total marks across all papers
2. Average marks per paper
3. Frequency (how many papers it appeared in out of 5)
4. Priority rank (1 = most important)

Data:
| Topic              | Paper 1 | Paper 2 | Paper 3 | Paper 4 | Paper 5 |
|--------------------|---------|---------|---------|---------|---------|
| ER Model           | 10      | 10      | 5       | 10      | 5       |
| Relational Model   | 10      | 5       | 10      | 10      | 10      |
| SQL                | 15      | 20      | 15      | 20      | 15      |
| Normalization      | 15      | 15      | 20      | 15      | 15      |
| Transactions       | 10      | 10      | 10      | 10      | 15      |
| Concurrency Control| 10      | 5       | 10      | 5       | 10      |
| File Organization  | 5       | 10      | 5       | 5       | 5       |
| Recovery           | 5       | 5       | 5       | 5       | 5       |

Output the analysis as a table sorted by priority rank, with columns: Rank, Topic, Total Marks, Average, Frequency, Priority Level (High/Medium/Low).
```

### Chain 2 — Timetable Generation (uses Chain 1 output):
```
Using the topic priority analysis below, create a detailed day-wise study timetable.

[PASTE CHAIN 1 OUTPUT HERE]

Student details:
- Days remaining: 14
- Study hours per day: 4
- Weak topics: Normalization, Concurrency Control
- Strong topics: SQL, ER Model

Rules for the timetable:
1. High-priority topics get more days and appear earlier
2. Weak topics get extra time regardless of priority
3. Include at least 2 revision days at the end
4. Each day should have a clear focus topic and secondary topic
5. Include a 30-minute daily quick-revision slot

Output as a table with columns: Day, Date, Focus Topic (2.5 hrs), Secondary Topic (1 hr), Quick Revision (30 min), Goal for the Day.
```

### Chain 3 — Feasibility Review (uses Chain 2 output):
```
You are a critical exam preparation reviewer. Review the following study timetable for a DBMS exam:

[PASTE CHAIN 2 OUTPUT HERE]

Check for:
1. Is every high-priority topic covered adequately?
2. Are weak topics given enough extra time?
3. Is the daily study load realistic (not more than 4 hours)?
4. Are revision days placed properly?
5. Is there any topic that is missing or under-represented?

If you find problems, suggest specific changes. Output a revised timetable if needed.
Also add a confidence score (1-10) for how well this plan prepares the student.
```

### Output Observed:
- Chain 1 gave accurate topic ranking ✓
- Chain 2 produced detailed, personalized timetable ✓
- Chain 3 caught that Recovery topic was underrepresented and suggested fixes ✓
- Confidence score: 8/10

### Why This Change:
- **Logical**: Breaking into chains makes each step focused and accurate
- Follows the prompt chaining technique from class

---

## Version 4: Final Optimized Version (CLEAR: Adaptive, Reflective)

### Changes Made:
- Added **adaptive inputs** (exam date, strong/weak self-rating)
- Added **reflective self-check** in the prompt itself
- Added **structured JSON output** option
- Added **responsible-AI disclaimers**

### Chain 1 — Enhanced Topic Analysis:
```
You are an expert exam preparation coach specializing in engineering exams.

TASK: Analyze previous year question papers and rank topics by exam importance.

INPUT DATA — Topic-wise marks from 5 DBMS question papers (VTU pattern):
| Topic              | Jun'22 | Dec'22 | Jun'23 | Dec'23 | Jun'24 |
|--------------------|--------|--------|--------|--------|--------|
| ER Model           | 10     | 10     | 5      | 10     | 5      |
| Relational Model   | 10     | 5      | 10     | 10     | 10     |
| SQL                | 15     | 20     | 15     | 20     | 15     |
| Normalization      | 15     | 15     | 20     | 15     | 15     |
| Transactions       | 10     | 10     | 10     | 10     | 15     |
| Concurrency Control| 10     | 5      | 10     | 5      | 10     |
| File Organization  | 5      | 10     | 5      | 5      | 5      |
| Recovery           | 5      | 5      | 5      | 5      | 5      |

REQUIRED OUTPUT (as a markdown table):
| Rank | Topic | Total Marks (out of 400) | Avg per Paper | Appeared in X/5 Papers | Trend (↑↓→) | Priority |
|------|-------|--------------------------|---------------|------------------------|-------------|----------|

RULES:
- Rank by total marks, breaking ties by frequency
- Trend: compare last 2 papers to first 2 papers
- Priority: High (top 3), Medium (next 3), Low (rest)
- Do NOT make up data. Use only the numbers provided above.

After creating the table, reflect: "Have I ranked them correctly? Let me double-check the totals."
```

### Chain 2 — Personalized Timetable:
```
You are an expert exam preparation coach. Using the topic analysis below, create a personalized study timetable.

TOPIC ANALYSIS:
[PASTE CHAIN 1 OUTPUT]

STUDENT PROFILE:
- Exam date: 14 days from now
- Available study hours: 4 hours/day (morning 2 hrs, evening 2 hrs)
- Self-rated weak topics: Normalization, Concurrency Control
- Self-rated strong topics: SQL, ER Model
- Preferred study style: Theory first, then practice problems

TIMETABLE RULES:
1. Days 1-10: Learning phase (focus on new topics)
2. Days 11-12: Practice phase (solve past paper questions)
3. Days 13-14: Revision phase (review notes + weak areas)
4. High-priority + weak topics = most time
5. Strong topics = less time but still included
6. Each day: Focus Topic (2 hrs) + Secondary Topic (1.5 hrs) + Quick Recap (30 min)
7. Include specific tasks (e.g., "Solve 3NF examples", not just "Study Normalization")

OUTPUT FORMAT — Markdown table:
| Day | Phase    | Focus Topic (2 hrs)         | Secondary (1.5 hrs)       | Recap (30 min)    | Specific Tasks                          |
|-----|----------|-----------------------------|---------------------------|-------------------|-----------------------------------------|

After creating the timetable, self-check:
- "Does every High-priority topic appear at least 3 times?"
- "Are weak topics given extra sessions?"
- "Is the last 2 days reserved for revision?"
```

### Chain 3 — Review & Adjust:
```
You are a critical academic advisor. Review this study plan:

[PASTE CHAIN 2 OUTPUT]

REVIEW CHECKLIST:
1. ✅ Every high-priority topic covered at least 3 times?
2. ✅ Weak topics (Normalization, Concurrency) have extra sessions?
3. ✅ Daily load ≤ 4 hours?
4. ✅ Revision days at the end?
5. ✅ Past paper practice included?
6. ✅ No topic completely missing?

For each checklist item, write PASS or FAIL with explanation.

If any item fails, provide a REVISED timetable fixing only the failed items.

Overall confidence score: X/10
Recommendation: [Ready to follow / Needs adjustment / Major rework needed]

IMPORTANT: This is a study suggestion only. The student should adapt it based on their actual understanding and energy levels. This AI-generated plan is not a substitute for self-awareness about one's preparation level.
```

### Output Observed:
- Highly detailed, personalized timetable ✓
- Self-check caught missing practice sessions for Recovery topic ✓
- Confidence score: 9/10 ✓
- Responsible-AI disclaimer included ✓

### Why This Change:
- **Adaptive**: Added student profile for personalization
- **Reflective**: Added self-check steps in the prompt

---

## Summary of Prompt Evolution

| Version | Technique Added              | Improvement Seen                        |
|---------|-----------------------------|-----------------------------------------|
| V1      | None (basic)               | Generic, unstructured output            |
| V2      | Role + Structure           | Better format, still not personalized   |
| V3      | Prompt Chaining (3 chains) | Accurate ranking, detailed timetable    |
| V4      | CLEAR (Adaptive+Reflective)| Self-checking, personalized, responsible|

---

## CLEAR Framework Application Summary

| CLEAR Aspect | How We Applied It                                              |
|--------------|----------------------------------------------------------------|
| **Concise**  | Removed filler words, used bullet points and tables            |
| **Logical**  | Split into 3 chained prompts with logical flow                 |
| **Explicit** | Specified exact output format (table), column names, rules     |
| **Adaptive** | Added student profile (weak topics, study hours, style)        |
| **Reflective**| Added self-check instructions ("reflect", "double-check")     |
