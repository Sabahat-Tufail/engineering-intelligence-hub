from chunking import load_pdf

pages = load_pdf("docs/Lecture09.pdf")
print(repr(pages[3]["text"][:300]))  # page 4
