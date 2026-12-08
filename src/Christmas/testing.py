
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm

file_name = "printer_test.pdf"

# A4 page dimensions
page_width, page_height = A4

mm = mm *70/60
mm = mm * 7/8
mm = mm * 7/6.8
# Brother HL-L8260CDW nominal unprintable margins
LEFT_MARGIN = 4.23 * mm
TOP_MARGIN = 4.23 * mm

# Line length
LINE_LENGTH = 70 * mm

# Create PDF
c = canvas.Canvas(file_name, pagesize=A4)

c.setLineWidth(0.25)

# Top-left corner of printable area
x = LEFT_MARGIN + 100
y = page_height - 100 - TOP_MARGIN

# Horizontal line: 70 mm
c.line(x, y, x + LINE_LENGTH, y)

# Vertical line: 70 mm
c.line(x, y, x, y - LINE_LENGTH)

c.save()

print(f"Created {file_name}")
