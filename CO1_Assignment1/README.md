# CO1 – Assignment 1
## Design, Analyse and Validate an Efficient Search Strategy
### for a Large-Scale Student Record System

**Course:** Design and Analysis of Algorithms  
**CO1:** Algorithm fundamentals, efficiency analysis, asymptotic analysis,  
mathematical analysis, recurrence analysis, Master Theorem, substitution, etc.  
**Total Marks:** 50  

---

## Folder Structure

```
CO1_Assignment1/
├── README.md
├── Task01/   – Design the Algorithm (3 strategies)
├── Task02/   – Identify the Basic Operation
├── Task03/   – Derive Time-Complexity Function
├── Task04/   – Best / Average / Worst-Case Analysis
├── Task05/   – Asymptotic Analysis
├── Task06/   – Formulate Recurrence Relation
├── Task07/   – Solve Recurrence Relation
├── Task08/   – Implement and Test the Algorithms
├── Task09/   – Record Experimental Performance
├── Task10/   – Compare Theory with Experiment
├── Task11/   – Recommend and Defend Final Design
└── Task12/   – Day-4 Design Challenge (50k searches/hour)
```

Each Task folder contains:
- Python code (where applicable)
- Pseudocode
- Sample Input / Output
- Logic / Explanation answering exactly what the task asks

---

## Three Algorithmic Strategies Used Throughout

| # | Strategy            | Type      | Preprocessing     | Search Cost      |
|---|---------------------|-----------|-------------------|------------------|
| 1 | Linear Search       | Iterative | None              | Θ(n)             |
| 2 | Binary Search       | Recursive | Sort Θ(n log n)   | Θ(log n)         |
| 3 | Hash-Table Search   | Hashing   | Build table Θ(n)  | Θ(1) expected    |

---

## How to Run the Code

```bash
python Task01/linear_search.py
python Task01/binary_search.py
python Task01/hash_search.py
python Task08/test_all.py
```

Python 3.10+ required.

---

**Student:** [Student Name]  
**Register Number:** [Register Number]  
**Academic Year:** 2025–26
