from fpdf import FPDF

pdf = FPDF()
pdf.add_page()

pdf.set_font("Arial", size=16)
pdf.cell(200, 10, "Vehicle Detection Project Report", ln=True, align='C')

pdf.set_font("Arial", size=12)
pdf.multi_cell(0, 10, "This project detects and counts vehicles in a video using OpenCV...")

pdf.output("vehicle_detection_report.pdf")
