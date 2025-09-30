import pandas as pd
filename = 'healthcare_modified.xlsx'
pd.ExcelFile(filename).sheet_names
list(pd.read_excel(filename,None).keys())
writer = pd.ExcelWriter("combineddata.xlsx", engine='xlsxwriter')
Combined = pd.DataFrame()
for sheet in pd.ExcelFile(filename).sheet_names:
    df = pd.read_excel(filename, sheet_name = sheet)
    Combined = pd.concat([Combined, df])
    

Combined.to_excel(writer, sheet_name="AllData", index=False)
writer.close()
