import numpy as np
import pandas as pd
from openpyxl import Workbook
import glob

files = glob.glob("*.xlsx")
dataframe_list = []

def converting_to_dataframes(files):
    for file in files:
        dataframe = pd.read_excel(file)
        dataframe_list.append(dataframe)

def concatenation_as_dataframes():
    master_dataframe = pd.concat(dataframe_list, axis=1)
    print(master_dataframe)
    master_dataframe.to_excel("final.xlsx", index = False)

converting_to_dataframes(files)
concatenation_as_dataframes()















