‖ Introduction:
    It is a mini project that uses Pandas and Openpyxl to merge multiple excel files. The files consist of information of employees like their salaries, phone numbers, emails, working hours, attendance rates, etc. These files are randomly generated and will be merged into a single excel sheet.

‖ What This Script Actually Does:
    The code is broken down into three clean, straightforward steps:
        converting_to_dataframes: Grabs all six of your separate Excel files and loads them into memory using pandas.
        
        concatenation_as_dataframes: Stitches those sheets together side-by-side (column-wise) and dumps them into a brand-new file called final.xlsx.
        
        sheet_styling: Opens up that new final.xlsx file with openpyxl, reads through every single cell to find the longest piece of text, and expands the column widths with a bit of extra breathing room. 


‖ If you want to change:
     the file names: Just update the files list at the top of the script with your own file names.
     more/less column padding: Look inside the sheet_styling function. You can tweak the max_len + 5 number. Change it to + 2 if you want it tighter, or + 10 if you like plenty of whitespace.