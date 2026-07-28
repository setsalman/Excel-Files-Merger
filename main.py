import pandas as pd
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter

files = ["names.xlsx", "phones.xlsx", "emails.xlsx", "attendance.xlsx", "salaries.xlsx", "work_hrs.xlsx"]
dataframe_list = []

def converting_to_dataframes(files):
    for file in files:
        dataframe = pd.read_excel(file)
        dataframe_list.append(dataframe)

def concatenation_as_dataframes():
    master_dataframe = pd.concat(dataframe_list, axis=1)
    print(master_dataframe) # Just for checking; this can be commented out if you don't want to print the dataframe
    master_dataframe.to_excel("final.xlsx", index = False)

def sheet_styling():
    workbook = load_workbook("final.xlsx")
    worksheet = workbook.active

    for col in worksheet.columns:
        max_len = 0
        col_letter = get_column_letter(col[0].column) 
        
        for cell in col:
            if cell.value is not None:
                # Convert cell to string and check length
                cell_len = len(str(cell.value))
                if cell_len > max_len:
                    max_len = cell_len
                    
        worksheet.column_dimensions[col_letter].width = max(max_len + 5, 12)
        workbook.save("final.xlsx")

def main():
    converting_to_dataframes(files)
    concatenation_as_dataframes()
    sheet_styling()

if __name__ == "__main__":
    main()
    














