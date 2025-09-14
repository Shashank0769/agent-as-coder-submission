import argparse
import pandas as pd
import pdfplumber
import importlib
import importlib.util
from importlib import import_module
import sys
import os

def read_csv(target):
    path = f"data/{target}/result.csv"
    df = pd.read_csv(path)
    print("CSV data loaded:")
    print(df.head())
    return df

def read_pdf(target):
    path = f"data/{target}/{target} sample.pdf"
    with pdfplumber.open(path) as pdf:
        text = ""
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    print("PDF text preview:")
    print(text[:500])  # print first 500 chars
    return text

def write_parser(target):
    parser_code = f'''
import pandas as pd
import pdfplumber
import re

def parse(pdf_path: str) -> pd.DataFrame:
    rows = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            lines = text.split("\\n")
            for line in lines:
                print("Parsing line:", repr(line))  # show invisible characters
                print("Character details:")
                # for i, ch in enumerate(line):
                #     print(f" {{i}}: {{repr(ch)}} code: {{ord(ch)}}")

                if "Date" in line and "Description" in line:
                    continue  # skip header

                if re.search(r"^\\d{{2}}-\\d{{2}}-\\d{{4}}", line):
                    print("Line starts with a date!")
                else:
                    print("Line does NOT start with a date!")
                match1 = re.match(r"(\\d{{2}}-\\d{{2}}-\\d{{4}})\\s+(.*?)\\s+([\\d,]+\\.\\d{{2}})\\s+([\\d,]+\\.\\d{{2}})\\s*$", line)
                match2 = re.match(r"(\\d{{2}}-\\d{{2}}-\\d{{4}})\\s+(.*?)\\s+([\\d,]+\\.\\d{{2}})\\s+([\\d,]+\\.\\d{{2}})\\s+([\\d,]+\\.\\d{{2}})\\s*$", line)
                if match2:
                    print("Match pattern B found")
                    date = match2.group(1)
                    description = match2.group(2).strip()
                    debit_amt = match2.group(3).strip()
                    credit_amt = match2.group(4).strip()
                    balance = match2.group(5).strip()
                elif match1:
                    print("Match pattern A found")
                    date = match1.group(1)
                    description = match1.group(2).strip()
                    amount1 = match1.group(3).strip()
                    balance = match1.group(4).strip()
                    # Decide based on description
                    if "Credit" in description:
                        credit_amt = amount1
                        debit_amt = ""
                    else:
                        debit_amt = amount1
                        credit_amt = ""
                else:
                    print("No match found")
                    continue

                def parse_amount(value):
                    try:
                        return float(value.replace(",", ""))
                    except:
                        return float('nan')

                debit = parse_amount(debit_amt) if debit_amt else float('nan')
                credit = parse_amount(credit_amt) if credit_amt else float('nan')
                balance = parse_amount(balance)

                row = {{
                    "Date": date,
                    "Description": description,
                    "Debit Amt": debit,
                    "Credit Amt": credit,
                    "Balance": balance
                }}
                rows.append(row)





    return pd.DataFrame(rows)
'''
    parser_file = f"custom_parser/{target}_parser.py"
    os.makedirs("custom_parser", exist_ok=True)
    with open(parser_file, "w") as f:
        f.write(parser_code)
    print(f"Parser written to {parser_file}")
    return parser_file


def test_parser(target):
    parser_file = f"custom_parser/{target}_parser.py"
    spec = importlib.util.spec_from_file_location(f"{target}_parser", parser_file)
    parser_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(parser_module)

    pdf_path = f"data/{target}/{target} sample.pdf"
    csv_path = f"data/{target}/result.csv"
    
    df_parsed = parser_module.parse(pdf_path)
    df_expected = pd.read_csv(csv_path)

    if df_parsed.equals(df_expected):
        print("Test Passed ✅")
        return True
    else:
        print("Test Failed ❌")
        print("Expected:")
        print(df_expected)
        print("Got:")
        print(df_parsed)
        return False

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--target", required=True, help="Target bank code")
    args = parser.parse_args()
    target = args.target

    print(f"Target bank: {target}")

    df_expected = read_csv(target)
    pdf_text = read_pdf(target)

    parser_file = write_parser(target)

    print("\nRunning test...")
    success = test_parser(target)

    if success:
        print("\nParser generated and verified successfully!")
    else:
        print("\nParser test failed. Please update parsing logic.")

if __name__ == "__main__":
    main()
