import pandas as pd 
import os
from sqlalchemy import create_engine
import logging
import time
# Create the logs directory if it doesn't exist


logging.basicConfig(
    filename=os.path.join("logs/first.log"),
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filemode='a'
)

engine=create_engine('sqlite:///mydatabase 2.db')

def ingest_data(df,table_name, engine):
    df.to_sql('uber_data', con=engine, if_exists='replace', index=False)
    
# Load the CSV file into a DataFrame and save it to the SQLite database

def load_data():
    start= time.time()
    df=pd.read_csv('uber request data 2.csv')
    df.to_sql('uber_data', con=engine, if_exists='replace', index=False)
    logging.basicConfig(level=logging.INFO)
    logging.info("Data loaded and saved to SQLite database successfully.")
    ingest_data(df, "uber request data 2"[:-4], engine)
    logging.info(df.shape)
    end=time.time()
    total_time=(end-start)/60
    logging.info(f"Total time taken to load data: {total_time} minutes")
    df.head()

if __name__ == "__main__":
    load_data()