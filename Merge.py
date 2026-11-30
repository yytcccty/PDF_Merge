from pypdf import PdfWriter

if __name__ == '__main__':

    path = "C:/Users/76925/OneDrive - The Hong Kong Polytechnic University/Documents/Courses/AAE6001/Certificates/"
    merger = PdfWriter()

    pdf_files = [path + f"No_{i}.pdf" for i in range(1, 11)]

    for pdf in pdf_files:
        merger.append(pdf)

    merger.write(path + "Merged.pdf")
    merger.close()  # 可选，但建议加上

    print("Finished successfully")

