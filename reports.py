import csv
from tkinter import messagebox
from openpyxl import Workbook
from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph,
    Spacer
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

from database import get_all_students


def export_excel():

    students = get_all_students()

    wb = Workbook()

    ws = wb.active

    ws.title = "Students"

    headers = [
        "ID",
        "Name",
        "Age",
        "Gender",
        "Course",
        "Email",
        "Phone"
    ]

    ws.append(headers)

    for student in students:
        ws.append(student)

    wb.save("students.xlsx")

    messagebox.showinfo(
        "Success",
        "Excel file exported successfully!"
    )


def export_csv():

    students = get_all_students()

    with open(
        "students.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "ID",
            "Name",
            "Age",
            "Gender",
            "Course",
            "Email",
            "Phone"
        ])

        writer.writerows(students)

    messagebox.showinfo(
        "Success",
        "CSV file exported successfully!"
    )


def export_pdf():

    students = get_all_students()

    pdf = SimpleDocTemplate(
        "students_report.pdf"
    )

    styles = getSampleStyleSheet()

    content = []

    title = Paragraph(
        "Student Management Report",
        styles["Title"]
    )

    content.append(title)

    content.append(
        Spacer(1, 20)
    )

    table_data = [
        [
            "ID",
            "Name",
            "Age",
            "Gender",
            "Course",
            "Email",
            "Phone"
        ]
    ]

    for student in students:
        table_data.append(student)

    table = Table(table_data)

    table.setStyle(
        TableStyle([
            (
                "BACKGROUND",
                (0, 0),
                (-1, 0),
                colors.darkblue
            ),

            (
                "TEXTCOLOR",
                (0, 0),
                (-1, 0),
                colors.white
            ),

            (
                "GRID",
                (0, 0),
                (-1, -1),
                1,
                colors.black
            ),

            (
                "BACKGROUND",
                (0, 1),
                (-1, -1),
                colors.whitesmoke
            )
        ])
    )

    content.append(table)

    pdf.build(content)

    messagebox.showinfo(
        "Success",
        "PDF exported successfully!"
    )