
from pathlib import Path
from pypdf import PdfReader

data_folder = Path("data")

for file in data_folder.glob("*.pdf"):
    print(f"\nReading: {file.name}")

    reader = PdfReader(file)

    print("Total pages:", len(reader.pages))

    for page_number, page in enumerate(reader.pages):
        text = page.extract_text()

        if text:
            print(text[:500])
            break
