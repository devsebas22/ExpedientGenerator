import fitz, os, glob

folder = r"C:\Users\smogo\Downloads\ADIELA ZAPATA HERRERA"
total = landscape = 0

for f in sorted(glob.glob(os.path.join(folder, "*.pdf"))):
    doc = fitz.open(f)
    for page in doc:
        total += 1
        if page.rect.width > page.rect.height:
            landscape += 1
    doc.close()

print(f"Total: {total}, Landscape: {landscape}, Portrait: {total - landscape}")