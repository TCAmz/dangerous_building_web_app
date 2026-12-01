import streamlit as st
import pandas as pd


#get file, make it to a dataframe and return it
def create_df(file):
    df = pd.read_csv(file)
    return df

