from openpyxl import Workbook, load_workbook
from openpyxl.utils import get_column_letter
import pandas as pd
workbook = load_workbook('combineddata.xlsx')
worksheet = workbook.worksheets 
print(worksheet)
Alldata = workbook['AllData']
print([cell.value for cell in Alldata[1]])
sourceindex = [cell.value for cell in Alldata[1]].index("Medical Condition")
unique_values = set()
for row in Alldata.iter_rows(min_row = 2, values_only=True):
    value = row[sourceindex]
    unique_values.add(value)

print(unique_values)
print(len(unique_values))

new_column = Alldata.max_column + 3
Alldata.cell(1, new_column).value = "Condition Code"
Alldata.cell(1, new_column+1).value = "Patient Code"
Alldata.cell(1, new_column+2).value = "Billing Code"

