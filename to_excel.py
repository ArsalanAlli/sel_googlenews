import pandas as pd
import os

def save_to_excel(data):
    file_name = "output.xlsx"
    if os.path.exists(file_name):
        existing_data = pd.read_excel(file_name)
        df = pd.concat([existing_data, pd.DataFrame(data)], ignore_index=True)
        df.to_excel(file_name, index=False)
        print("data Appended to existing file")

    else:
        # If the file does not exist, create a new Excel file
        df = pd.DataFrame(data)
        df.to_excel(file_name, index=False)
        print("New Excel file created with data.")