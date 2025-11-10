import openpyxl

def read_excel(path, sheet_name='Sheet1'):
    wb = openpyxl.load_workbook(path)
    ws = wb[sheet_name]
    data = []
    headers = [cell.value for cell in ws[1]]
    for row in ws.iter_rows(min_row=2, values_only=True):
        entry = dict(zip(headers, row))
        data.append(entry)
    return data