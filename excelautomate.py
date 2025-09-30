from openpyxl import Workbook, load_workbook
from openpyxl.utils import get_column_letter
import pandas as pd

df = pd.read_excel('healthcare.xlsx')


df['Medication'].unique()


writer = pd.ExcelWriter('healthcare_modified.xlsx', engine= 'xlsxwriter')
for state in df['Medication'].unique():
    newDf = df[df['Medication'] == state]
    newDf.to_excel(writer, sheet_name = state, index=False)

writer.close()

#wb = load_workbook('healthcare.xlsx')
#ws = wb.active
#ws['A1'].value = 'Patient Name'

#def access_data():
#
   # for row in range(1, 11):
   #     for col in range(1, 6):
    #        char = get_column_letter(col)
    #        ws[char + str(row)] = char + str(row)


#print(access_data())









