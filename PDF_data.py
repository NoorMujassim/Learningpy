import pdfplumber
import pandas as pd

pdf_path = r"D:\PDF\438904.pdf"
output_excel = r"D:\PDF\438904_manual_extracted.xlsx"

rows = []

with pdfplumber.open(pdf_path) as pdf:
    for page in pdf.pages:
        text = page.extract_text()
        lines = text.split('\n')
        for line in lines:
            # Try to extract lines that look like item rows
            if any(char.isdigit() for char in line) and len(line.split()) > 5:
                rows.append(line.split())

# Convert to DataFrame (you may need to adjust columns based on actual structure)
df = pd.DataFrame(rows)
df.to_excel(output_excel, index=False)

print(f"✅ Raw text extracted and saved to: {output_excel}")
