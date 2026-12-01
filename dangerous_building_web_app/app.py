'''
This is a game to raise awareness of classroom phone distractions and it leads you through 4 years of high school in 4 levels

Using Streamlit and Pandas modules

License of Creative Common: GWHS Way to Graduate game by Thanh Cao is marked CC0 1.0 Universal

'''

import streamlit as st
import backend


st.set_page_config(page_title="Dangerous Building Philadelphia", layout="wide")

home = st.Page("views/home.py", title="Overview", default=True)
data = st.Page("views/data.py", title="Data Analytics")
resources = st.Page("views/resources.py", title="Resources")

pg = st.navigation([home, data, resources])

pg.run()