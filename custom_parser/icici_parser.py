
import pandas as pd
import pdfplumber
import re

def parse(pdf_path: str) -> pd.DataFrame:
    rows = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            lines = text.split("\n")
            for line in lines:
                print("Parsing line:", repr(line))  # show invisible characters
                print("Character details:")
                # for i, ch in enumerate(line):
                #     print(f" {i}: {repr(ch)} code: {ord(ch)}")

                if "Date" in line and "Description" in line:
                    continue  # skip header

                if re.search(r"^\d{2}-\d{2}-\d{4}", line):
                    print("Line starts with a date!")
                else:
                    print("Line does NOT start with a date!")
                match1 = re.match(r"(\d{2}-\d{2}-\d{4})\s+(.*?)\s+([\d,]+\.\d{2})\s+([\d,]+\.\d{2})\s*$", line)
                match2 = re.match(r"(\d{2}-\d{2}-\d{4})\s+(.*?)\s+([\d,]+\.\d{2})\s+([\d,]+\.\d{2})\s+([\d,]+\.\d{2})\s*$", line)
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

                row = {
                    "Date": date,
                    "Description": description,
                    "Debit Amt": debit,
                    "Credit Amt": credit,
                    "Balance": balance
                }
                rows.append(row)





    return pd.DataFrame(rows)
