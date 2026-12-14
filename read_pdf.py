from pypdf import PdfReader

reader = PdfReader("notes.pdf")
print("Number of pages:", len(reader.pages))

first_page = reader.pages[0]
print(first_page.extract_text())
