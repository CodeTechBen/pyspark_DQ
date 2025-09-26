'''This script extracts data from a API endpoint and saves it as a CSV file.'''
import requests
import pandas as pd
import os

def get_data(url) -> pd.DataFrame:
    '''This pulls data from a API endpoint and returns it as a pandas dataframe'''
    pass

def load_data(df: pd.DataFrame, filename: str = "data.csv") -> None:
    '''This saves the dataframe as a csv file'''
    pass

if __name__ == "__main__":
    df = get_data('https://fakestoreapi.com/products')
    load_data(df)