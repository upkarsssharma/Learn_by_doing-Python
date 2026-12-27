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

## Next Up
- **Part II (Ch. 10–16):** Strings, Lists, Tuples, Sets, Dictionaries, Comprehensions & `assert`, and Regex.
