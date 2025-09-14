
# Agent-as-Coder Challenge Submission

This project implements the **Agent-as-Coder** challenge where an autonomous agent reads a PDF bank statement, generates a parser dynamically, extracts transaction data, and verifies it against an expected CSV.

---

## ✅ Project Structure

```
AI-AGENT-CHALLENGE/
├── agent.py
├── custom_parser/
│   ├── __init__.py
│   └── icici_parser.py
├── data/
│   └── icici/
│       ├── icici sample.pdf
│       └── result.csv
└── README.md
```

---

## 📦 How to run (5-step instructions)

1. **Clone the repository**:
   ```bash
   git clone https://github.com/your-username/agent-as-coder-submission.git
   cd agent-as-coder-submission
   ```

2. **Run the agent for the ICICI bank statement**:
   ```bash
   python agent.py --target icici
   ```

3. The agent will:
   - Read `data/icici/icici sample.pdf` and `result.csv`.
   - Generate a parser at `custom_parser/icici_parser.py`.
   - Parse the PDF and compare it with the CSV.

4. The output will indicate:
   - ✅ if the parser passes all test cases.
   - ❌ if any discrepancy is found between parsed data and the expected CSV.

5. You can inspect the generated parser or modify it to handle edge cases if needed.

---

## 🧠 Agent Diagram & Workflow

The agent follows a loop-based architecture with the following steps:

1. **Plan** – The agent identifies the task: parse the PDF and extract transaction details.
2. **Generate code** – It dynamically writes a parser function (`parse()`) using regular expressions and logic tailored to the PDF format.
3. **Run tests** – The agent runs the parser on sample data and compares the output with the expected CSV using `DataFrame.equals()`.
4. **Self-fix** – If parsing fails, the agent refines its logic and retries up to 3 times.
5. **Complete or report failure** – Once the output matches the expected result, the agent confirms success.

This approach ensures automation, adaptability, and fault-tolerance in data extraction tasks.

---

## 📋 Notes

- The parser currently handles date-based lines and differentiates debit/credit transactions based on keywords.
- The solution is modular and can be extended to other banks by adding new entries in the `data/` folder.
- The agent's loop ensures that parsing logic is refined automatically during test failures.

---

## 📂 Additional Information

- **Language**: Python 3.x
- **Dependencies**:
  - `pandas`
  - `pdfplumber`
- Install dependencies using:
  ```bash
  pip install pandas pdfplumber
  ```

---

Thank you for reviewing this submission! The code structure follows the challenge requirements, ensuring clarity, robustness, and reproducibility.
