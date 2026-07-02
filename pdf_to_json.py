import fitz
import json
import os

pdfs = os.listdir("pdfs")

for pdf_file in pdfs:

    if pdf_file.endswith(".pdf"):

        print(f"Processing {pdf_file}")

        doc = fitz.open(f"pdfs/{pdf_file}")

        chunks = []

        for page_num in range(len(doc)):

            page = doc[page_num]

            text = page.get_text()

            chunks.append({
                "source": "pdf",
                "pdf_name": pdf_file,
                "page": page_num + 1,
                "text": text
            })

        data = {
            "chunks": chunks
        }

        with open(
            f"jsons/{pdf_file}.json",
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                data,
                f,
                indent=4,
                ensure_ascii=False
            )

print("PDF Processing Complete")