# Learn by Doing: Python — Student Companion Repo

*Zero से Real Projects तक — एक साथ बैठकर सीखिए*  
**Author:** Er. Upkar Sharma  
**Series Companion:** *Learn by Doing: Data Science*

---

इस repository में **किताब के सभी runnable Notebooks, Python Scripts, Sample Datasets, Mini-Projects, Capstone Projects, और `अब आपकी बारी` Exercises के worked solutions** रखे हैं।

> **Note:** यह repo सिर्फ students की practice और hands-on code के लिए है। हर chapter की पूरी समझ और explanation के लिए किताब के साथ इसे खोलकर रखिए।

## इस Repo में क्या है

```text
Learn_by_doing-Python/
├── notebooks/         # Chapter-wise interactive Jupyter Notebooks (ch01.ipynb …)
├── code/              # Copy-free, ready-to-run .py scripts per chapter
├── solutions/         # "अब आपकी बारी" tasks के पूरे worked solutions
├── data/              # Offline sample CSV / JSON files (later chapters)
├── mini_projects/     # 3 practical mini-projects (Ch. 30, 34, 36)
├── capstones/         # 2 major capstone projects (Ch. 38–41)
├── tests/             # Simple checks verifying all scripts & notebooks run
└── requirements.txt   # Required Python packages
```

## Quick Start (VS Code + Python 3.12+)

1. Python version check कीजिए:
   ```bash
   python3 --version      # Windows पर: python --version
   ```
2. Virtual environment (`venv`) बनाइए और activate कीजिए:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate       # Mac / Linux
   .venv\Scripts\activate          # Windows
   ```
3. Packages install कीजिए (notebook व आगे के chapters के लिए):
   ```bash
   pip install -r requirements.txt
   ```
4. पहला script चलाइए:
   ```bash
   python3 code/ch01/01_chai_bill.py
   ```

> **Laptop setup में दिक्कत है?** नीचे दिए गए **Open in Colab** links पर click करके कोई भी notebook सीधे browser में भी चला सकते हैं (Part IV के local SQLite / MySQL / file chapters के लिए VS Code तैयार कर लीजिएगा)।

---

## Part I — Interactive Notebooks & Code (Ch. 1–9)

| Ch | Topic | GitHub Notebook | Open in Colab | Scripts | Solutions |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | 5 मिनट में आपका पहला Python Script | [`ch01.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch01.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch01.ipynb) | [`code/ch01/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch01) | [`solutions/ch01/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch01) |
| 2 | Python ही क्यों? और आपका Clean Workspace | [`ch02.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch02.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch02.ipynb) | [`code/ch02/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch02) | [`solutions/ch02/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch02) |
| 3 | Variables, Data Types, Literals और Comments | [`ch03.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch03.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch03.ipynb) | [`code/ch03/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch03) | [`solutions/ch03/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch03) |
| 4 | Operators और Expressions | [`ch04.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch04.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch04.ipynb) | [`code/ch04/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch04) | [`solutions/ch04/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch04) |
| 5 | Type Conversion और Explicit Type Casting | [`ch05.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch05.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch05.ipynb) | [`code/ch05/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch05) | [`solutions/ch05/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch05) |
| 6 | फैसले लेना — `if`, `elif`, `else` और Indentation | [`ch06.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch06.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch06.ipynb) | [`code/ch06/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch06) | [`solutions/ch06/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch06) |
| 7 | एक ही काम बार-बार — `while` और `for` Loops | [`ch07.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch07.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch07.ipynb) | [`code/ch07/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch07) | [`solutions/ch07/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch07) |
| 8 | Loops पर Control — `break`, `continue`, `pass`, `else` | [`ch08.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch08.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch08.ipynb) | [`code/ch08/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch08) | [`solutions/ch08/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch08) |
| 9 | Part I Checkpoint Lab — Console Bill & EMI Toolkit | [`ch09.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch09.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch09.ipynb) | [`code/ch09/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch09) | [`solutions/ch09/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch09) |

## Part II — Core Data Structures & Regex (Ch. 10–16)

| Ch | Topic | GitHub Notebook | Open in Colab | Scripts | Solutions |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 10 | Strings: Slicing, Formatting & Cleaning | [`ch10.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch10.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch10.ipynb) | [`code/ch10/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch10) | [`solutions/ch10/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch10) |
| 11 | Lists: Ordered, Mutable Collections | [`ch11.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch11.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch11.ipynb) | [`code/ch11/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch11) | [`solutions/ch11/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch11) |
| 12 | Tuples: Locking Data Down (`List vs Tuple`) | [`ch12.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch12.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch12.ipynb) | [`code/ch12/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch12) | [`solutions/ch12/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch12) |
| 13 | Sets & Frozen Sets (`List vs Tuple vs Set`) | [`ch13.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch13.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch13.ipynb) | [`code/ch13/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch13) | [`solutions/ch13/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch13) |
| 14 | Dictionaries: Real-World Records | [`ch14.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch14.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch14.ipynb) | [`code/ch14/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch14) | [`solutions/ch14/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch14) |
| 15 | Comprehensions & `assert` | [`ch15.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch15.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch15.ipynb) | [`code/ch15/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch15) | [`solutions/ch15/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch15) |
| 16 | Regular Expressions (`re`) | [`ch16.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch16.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch16.ipynb) | [`code/ch16/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch16) | [`solutions/ch16/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch16) |

## Part III — Reusable Code, Modern Python & Testing (Ch. 17–25)

| Ch | Topic | GitHub Notebook | Open in Colab | Scripts | Solutions |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 17 | Functions & Scope (`Local vs Global`) | [`ch17.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch17.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch17.ipynb) | [`code/ch17/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch17) | [`solutions/ch17/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch17) |
| 18 | `*args`, `**kwargs`, Docstrings & Type Hints | [`ch18.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch18.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch18.ipynb) | [`code/ch18/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch18) | [`solutions/ch18/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch18) |
| 19 | Recursion, `lambda`, `map`, `filter`, `reduce` | [`ch19.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch19.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch19.ipynb) | [`code/ch19/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch19) | [`solutions/ch19/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch19) |
| 20 | Iterators, Generators & `yield` | [`ch20.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch20.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch20.ipynb) | [`code/ch20/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch20) | [`solutions/ch20/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch20) |
| 21 | Closures & Decorators (`@decorator`) | [`ch21.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch21.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch21.ipynb) | [`code/ch21/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch21) | [`solutions/ch21/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch21) |
| 22 | Modules, Packages & Built-In Libraries | [`ch22.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch22.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch22.ipynb) | [`code/ch22/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch22) | [`solutions/ch22/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch22) |
| 23 | Files, Context Managers & `pickle` | [`ch23.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch23.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch23.ipynb) | [`code/ch23/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch23) | [`solutions/ch23/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch23) |
| 24 | Exception Handling & Logging | [`ch24.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch24.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch24.ipynb) | [`code/ch24/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch24) | [`solutions/ch24/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch24) |
| 25 | Debugging & Testing (`unittest vs pytest`) | [`ch25.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch25.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch25.ipynb) | [`code/ch25/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch25) | [`solutions/ch25/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch25) |

## Part IV — OOP, Databases, APIs, Data, Threading & Mini-Projects (Ch. 26–37)

| Ch | Topic | GitHub Notebook | Open in Colab | Code / Project | Solutions |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 26 | Classes, Objects & Constructors | [`ch26.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch26.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch26.ipynb) | [`code/ch26/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch26) | [`solutions/ch26/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch26) |
| 27 | OOP 4 Pillars | [`ch27.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch27.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch27.ipynb) | [`code/ch27/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch27) | [`solutions/ch27/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch27) |
| 28 | `@property`, Class/Static & Dunder Methods | [`ch28.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch28.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch28.ipynb) | [`code/ch28/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch28) | [`solutions/ch28/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch28) |
| 29 | SQLite Database (Zero-Setup CRUD) | [`ch29.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch29.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch29.ipynb) | [`code/ch29/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch29) | [`solutions/ch29/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch29) |
| 30 | **Mini-Project 1:** CLI Expense Tracker | [`ch30.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch30.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch30.ipynb) | [`01_expense_tracker/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/mini_projects/01_expense_tracker) | [`solutions/ch30/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch30) |
| 31 | Python with MySQL (`SQLite vs MySQL`) | [`ch31.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch31.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch31.ipynb) | [`code/ch31/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch31) | [`solutions/ch31/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch31) |
| 32 | Data Formats: CSV & JSON | [`ch32.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch32.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch32.ipynb) | [`code/ch32/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch32) | [`solutions/ch32/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch32) |
| 33 | Working with APIs (`requests` + HTTP) | [`ch33.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch33.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch33.ipynb) | [`code/ch33/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch33) | [`solutions/ch33/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch33) |
| 34 | **Mini-Project 2:** Weather App (Open-Meteo) | [`ch34.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch34.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch34.ipynb) | [`02_weather_app/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/mini_projects/02_weather_app) | [`solutions/ch34/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch34) |
| 35 | Arrays, NumPy & Pandas | [`ch35.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch35.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch35.ipynb) | [`code/ch35/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch35) | [`solutions/ch35/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch35) |
| 36 | **Mini-Project 3:** CSV Report Cleaner | [`ch36.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch36.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch36.ipynb) | [`03_csv_report_cleaner/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/mini_projects/03_csv_report_cleaner) | [`solutions/ch36/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch36) |
| 37 | Multi-Tasking: Python Threading | [`ch37.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch37.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch37.ipynb) | [`code/ch37/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch37) | [`solutions/ch37/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch37) |

## Part V — Major Capstone Projects & Launchpad (Ch. 38–42)

| Ch | Topic | GitHub Notebook | Open in Colab | Project Folder |
| :---: | :--- | :--- | :--- | :--- |
| 38 | **Capstone 1A:** Inventory & Billing — Design & DB | [`ch38.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch38.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch38.ipynb) | [`01_inventory_billing/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/capstones/01_inventory_billing) |
| 39 | **Capstone 1B:** Billing, Exports & `pytest` | [`ch39.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch39.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch39.ipynb) | [`01_inventory_billing/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/capstones/01_inventory_billing) |
| 40 | **Capstone 2A:** Live Market Data — Threaded Fetch | [`ch40.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch40.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch40.ipynb) | [`02_live_market_analyzer/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/capstones/02_live_market_analyzer) |
| 41 | **Capstone 2B:** Vectorized Analytics & Reports | [`ch41.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch41.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch41.ipynb) | [`02_live_market_analyzer/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/capstones/02_live_market_analyzer) |
| 42 | Portfolio Polish & Next: *Learn by Doing: Data Science* | [`ch42.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch42.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch42.ipynb) | — |

## Part VI — Data Toolkit & Visualization (Ch. 43–52)

| Ch | Topic | GitHub Notebook | Open in Colab | Scripts | Solutions |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 43 | NumPy Advance 1: Reshape, Broadcast & Indexing | [`ch43.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch43.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch43.ipynb) | [`code/ch43/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch43) | [`solutions/ch43/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch43) |
| 44 | NumPy Advance 2: Stack, View/Copy, `linalg` & `NaN` | [`ch44.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch44.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch44.ipynb) | [`code/ch44/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch44) | [`solutions/ch44/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch44) |
| 45 | Pandas Advance 1: `loc`/`iloc`, `assign`, `.str` & `apply` | [`ch45.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch45.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch45.ipynb) | [`code/ch45/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch45) | [`solutions/ch45/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch45) |
| 46 | Pandas Advance 2: `groupby`, `transform`, Pivot & `melt` | [`ch46.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch46.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch46.ipynb) | [`code/ch46/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch46) | [`solutions/ch46/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch46) |
| 47 | Pandas Advance 3: `merge`, `concat` & Missing Data | [`ch47.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch47.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch47.ipynb) | [`code/ch47/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch47) | [`solutions/ch47/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch47) |
| 48 | Pandas Advance 4: DateTime, Rolling, `MultiIndex` & Memory | [`ch48.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch48.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch48.ipynb) | [`code/ch48/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch48) | [`solutions/ch48/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch48) |
| 49 | Matplotlib: Bar, Line, Hist, Scatter & Subplots | [`ch49.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch49.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch49.ipynb) | [`code/ch49/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch49) | [`solutions/ch49/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch49) |
| 50 | Seaborn: Statistical Box, Violin & Correlation Heatmaps | [`ch50.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch50.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch50.ipynb) | [`code/ch50/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch50) | [`solutions/ch50/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch50) |
| 51 | Plotly: Interactive Charts & HTML Export | [`ch51.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch51.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch51.ipynb) | [`code/ch51/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch51) | [`solutions/ch51/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch51) |
| 52 | Bokeh: `ColumnDataSource`, Hover & Browser Layouts | [`ch52.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch52.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch52.ipynb) | [`code/ch52/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch52) | [`solutions/ch52/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch52) |

## Part VII — RESTful APIs, Flask, ML APIs & Deployment (Ch. 53–62)

| Ch | Topic | GitHub Notebook | Open in Colab | Scripts | Solutions |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 53 | Intro to APIs, REST & Flask Setup | [`ch53.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch53.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch53.ipynb) | [`code/ch53/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch53) | [`solutions/ch53/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch53) |
| 54 | REST CRUD: GET, POST, PUT, DELETE & JSON | [`ch54.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch54.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch54.ipynb) | [`code/ch54/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch54) | [`solutions/ch54/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch54) |
| 55 | Jinja Templates, Frontend & File Uploads | [`ch55.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch55.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch55.ipynb) | [`code/ch55/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch55) | [`solutions/ch55/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch55) |
| 56 | Blueprints, App Factory, Hooks & Pagination | [`ch56.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch56.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch56.ipynb) | [`code/ch56/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch56) | [`solutions/ch56/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch56) |
| 57 | API Security, API Key & Role Authorization | [`ch57.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch57.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch57.ipynb) | [`code/ch57/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch57) | [`solutions/ch57/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch57) |
| 58 | Testing Flask APIs Using `pytest` | [`ch58.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch58.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch58.ipynb) | [`code/ch58/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch58) | [`solutions/ch58/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch58) |
| 59 | Swagger UI & OpenAPI with Flask-RESTX | [`ch59.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch59.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch59.ipynb) | [`code/ch59/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch59) | [`solutions/ch59/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch59) |
| 60 | Performance Optimization & Flask-Caching | [`ch60.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch60.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch60.ipynb) | [`code/ch60/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch60) | [`solutions/ch60/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch60) |
| 61 | End-to-End ML API: EDA, Pipeline & `joblib` | [`ch61.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch61.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch61.ipynb) | [`code/ch61/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch61) | [`solutions/ch61/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch61) |
| 62 | Cloud Deploy: Render, AWS, Azure & GCP | [`ch62.ipynb`](https://github.com/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch62.ipynb) | [Colab](https://colab.research.google.com/github/upkarsssharma/Learn_by_doing-Python/blob/main/notebooks/ch62.ipynb) | [`code/ch62/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/code/ch62) · [`deploy/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/deploy) | [`solutions/ch62/`](https://github.com/upkarsssharma/Learn_by_doing-Python/tree/main/solutions/ch62) |

---
**Complete Companion Repo:** All **62 chapters**, **3 Mini-Projects**, **2 Major Capstones**, and **`deploy/` starter configs** are live, tested, and ready to run!

---

## License & Disclaimers

- **Code License:** Companion code, notebooks, tests, deploy templates, and sample CSV/JSON files are released under the [MIT License](LICENSE) © 2026 Er. Upkar Sharma.
- **Book Prose:** Text and visual summary sheets in the published book *Learn by Doing: Python* remain All Rights Reserved.
- **Trademarks:** Python, NumPy, Pandas, Matplotlib, Seaborn, Plotly, Bokeh, Flask, Flask-RESTX, Swagger, scikit-learn, joblib, pytest, gunicorn, Docker, Render, AWS, Microsoft Azure, Google Cloud Platform (GCP), VS Code, GitHub, Google Colab, SQLite, MySQL, and Open-Meteo are trademarks of their respective owners. This repository is an independent educational resource.
- **Sample Data:** Names, emails (`@example.in`/`@example.com`), store receipts, phone numbers, synthetic ML loan examples (Ch. 61), and offline market snapshot figures (Ch. 40–41) are illustrative placeholders for learning only — not real user data, live quotes, or financial/credit advice.


---

## Feedback & Errata (Revised Edition 2.0)

- **Found a typo or bug?** [Report it via GitHub Issues](https://github.com/upkarsssharma/Learn_by_doing-Python/issues/new?template=errata.yml) — valid corrections are checked before every print run.
- **Confirmed Corrections Log:** See [`ERRATA.md`](ERRATA.md) (credited if you opt in).

---

## Revised Edition 2.0 — Power-Ups, Deep Dives & Extensions

All companion scripts referenced in Edition 2.0's ★ Power-Up / Deep-Dive spreads and Capstone Extend It pages:

| Chapter / Page | Topic | Companion File(s) |
| :--- | :--- | :--- |
| Ch. 14 (`p.82`) | `enumerate`, `zip`, `:=`, `Counter`, `defaultdict`, `namedtuple` | [`04_enumerate_zip.py`](code/ch14/04_enumerate_zip.py) · [`05_collections_walrus.py`](code/ch14/05_collections_walrus.py) |
| Ch. 16 (`p.93`) | Structural Pattern Matching (`match / case`) | [`04_match_commands.py`](code/ch16/04_match_commands.py) · [`05_match_dicts.py`](code/ch16/05_match_dicts.py) |
| Ch. 18 (`p.105`) | Type Hints (`list[str]`, `X \| None`, `mypy`) | [`04_type_hints.py`](code/ch18/04_type_hints.py) |
| Ch. 22 (`p.124–125`) | `datetime` (IST), `pyproject.toml`, `ruff`/`black`, `.env` | [`04_datetime_ist.py`](code/ch22/04_datetime_ist.py) · [`05_dotenv_demo.py`](code/ch22/05_dotenv_demo.py) · [`pyproject.toml.example`](code/ch22/pyproject.toml.example) · [`.env.example`](code/ch22/.env.example) |
| Ch. 28 (`p.155`) | `@dataclass`, `__post_init__`, `frozen=True` | [`04_dataclass_product.py`](code/ch28/04_dataclass_product.py) |
| Ch. 29 (`p.160–161`) | SQLite `JOIN`, `Row`, Transactions & Indexes | [`04_join_rowfactory.py`](code/ch29/04_join_rowfactory.py) · [`05_transaction_rollback.py`](code/ch29/05_transaction_rollback.py) |
| Ch. 30 (`p.165`) | `argparse` CLI — Expense Tracker | [`mini_projects/01_expense_tracker/cli.py`](mini_projects/01_expense_tracker/cli.py) |
| Ch. 31 (`p.172`) | SQLAlchemy 2.x ORM | [`03_sqlalchemy_orm.py`](code/ch31/03_sqlalchemy_orm.py) |
| Ch. 33 (`p.184`) | HTTP Deep Dive (offline Flask fake API) | [`03_http_fake_api.py`](code/ch33/03_http_fake_api.py) |
| Ch. 37 (`p.205–206`) | Race condition, `Lock`, `ThreadPoolExecutor`, `asyncio` | [`04_race_lock.py`](code/ch37/04_race_lock.py) · [`05_thread_pool.py`](code/ch37/05_thread_pool.py) · [`06_asyncio_gather.py`](code/ch37/06_asyncio_gather.py) |
| Capstone 1 (`p.215`) | Extend It: Coupons (`InvalidCouponError`) & `GSTSlab` | [`extend_coupons.py`](capstones/01_inventory_billing/extend_coupons.py) |
| Capstone 2 (`p.222`) | Extend It: `ThreadPoolExecutor` refactor | [`extend_pool_benchmark.py`](capstones/02_live_market_analyzer/extend_pool_benchmark.py) |
| Ch. 56 (`p.290–291`) | Multi-file Flask Blueprints, Config & Error Handlers | [`code/ch56/kirana_api/`](code/ch56/kirana_api) |
| Ch. 57 (`p.297–298`) | Password Hashing (`werkzeug`) & JWT Login (`PyJWT`) | [`03_password_hash.py`](code/ch57/03_password_hash.py) · [`04_jwt_login.py`](code/ch57/04_jwt_login.py) |
| Ch. 59 (`p.307`) | FastAPI Comparison (Pydantic + Swagger) | [`03_fastapi_orders.py`](code/ch59/03_fastapi_orders.py) |
| Ch. 62 (`p.324`) | Render Deploy WSGI Entry Example | [`deploy/wsgi_example.py`](deploy/wsgi_example.py) |
