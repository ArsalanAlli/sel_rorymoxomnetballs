import pandas as pd
import os




def save_to_excel(data):
    file_name = 'output.xlsx'
    current_directory = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(current_directory, file_name)

    if os.path.exists(file_path):
        existing_data = pd.read_excel(file_path)
        df = pd.concat([existing_data, pd.DataFrame(data)], ignore_index=True)
        df.to_excel(file_name, index=False)
        print(".")

    else:
        # If the file does not exist, create a new Excel file
        df = pd.DataFrame(data)
        df.to_excel(file_path, index=False)
        print("New File created with Data")