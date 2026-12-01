'''
- A website gives information about dangerous buildings and show the data in charts
- Main python file

Using Streamlit and Pandas modules
'''

import streamlit as st
import backend


st.set_page_config(page_title="Dangerous Building Philadelphia", layout="wide")

home = st.Page("views/home.py", title="Overview", default=True)
data = st.Page("views/data.py", title="Data Analytics")
resources = st.Page("views/resources.py", title="Resources")

pg = st.navigation([home, data, resources])

pg.run()