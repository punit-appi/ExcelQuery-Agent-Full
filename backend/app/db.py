import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("postgresql+psycopg2://postgres:password@localhost:5432/excelquery")

def load_excel_to_db(excel_data: pd.ExcelFile):
    for sheet in excel_data.sheet_names:
        df = excel_data.parse(sheet)
        clean_name = sheet.strip().replace(" ", "_").lower()
        df.to_sql(clean_name, engine, if_exists="replace", index=False)
