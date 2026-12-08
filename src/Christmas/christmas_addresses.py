import numpy as np
import os
import openpyxl
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

ADDRESS_BOOK = 'Phone Numbers.xlsx'
OUT_FILE = 'Labels.pdf'

page_width, page_height = A4  # Get width and height of the page
COLS = 3
ROWS = 8
FONT_SIZE = 12
#LINE_HEIGHT = FONT_SIZE + 1
LINE_HEIGHT = 10.2
LEFT_MARGIN = 6
TOP_MARGIN = 10
CELL_WIDTH = int(page_width * 1.05 / COLS)

# Function to create a PDF
def create_pdf(file_name, d):
    def write_entry(text, y):
        lines = text.split("\n")
        while(len(lines) < 8): lines.append(".")
        for line in lines:
            line = line.strip()
#            c.drawString(x, y, line)
            c.drawString(x, y, ".")
            y -= LINE_HEIGHT
        c.rect(x, y+LINE_HEIGHT, CELL_WIDTH, LINE_HEIGHT * 8)
        return y

    c = canvas.Canvas(file_name, pagesize=A4)
    for page in d:
        c.setFont('Times-Roman', FONT_SIZE)
        x = LEFT_MARGIN  # X coordinate
        y = page_height - TOP_MARGIN  # Y measured from bottom of the page
        for row in page:
            y = page_height-LINE_HEIGHT-TOP_MARGIN
            for col in row: 
                y = write_entry(col, y)
            x += CELL_WIDTH
        c.showPage()        # new page
    c.save()

def get_data():
    wb = openpyxl.load_workbook(ADDRESS_BOOK)

    # Select the active sheet
    sheet = wb.active

    data = []
    # Read the data
    for row in sheet.iter_rows(min_row=1, max_row=200, values_only=True):
        if row[4] == "y":
            name = f"{row[1].strip()} {row[0].strip()}"
            address = row[3].strip()
            address = address.replace(",", "\n")
            name_and_address = f"{name}\n{address}"
            data.append(name_and_address)

    # reshape and pad using numpy
    data = np.array(data)

    # make sure we have a multiple of ROWS*COLS entries
    while data.shape[0] % (ROWS*COLS) > 0:
        data = np.append(data, [""])
    pages = data.shape[0] // (ROWS*COLS)
    data = data.reshape(pages,COLS,ROWS)
    return data

d = get_data()
# Create the PDF
create_pdf(OUT_FILE, d)
os.system(f"evince {OUT_FILE}")
