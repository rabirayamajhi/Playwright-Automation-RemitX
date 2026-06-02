
from openpyxl import load_workbook
def read_excel(path, sheet):

    workbook = load_workbook(path)

    worksheet = workbook[sheet]

    data = []

    for row in worksheet.iter_rows(values_only=True):
        data.append(row)

    return data