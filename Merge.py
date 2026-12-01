# Merge PDFs sequentially
from pypdf import PdfWriter

if __name__ == '__main__':

    path = ""
    merger = PdfWriter()

    pdf_files = [path + f"No_{i}.pdf" for i in range(1, 11)]

    for pdf in pdf_files:
        merger.append(pdf)

    merger.write(path + "Merged.pdf")
    merger.close()

    print("Finished successfully")

