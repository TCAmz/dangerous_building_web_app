'''
- A website gives information about dangerous buildings and show the data in charts
- Data page

Using Streamlit and Pandas modules
'''

import streamlit as st
import backend
import pandas as pd 

st.title("Dangerous Building Data Page")

#create dataframe for each file 
data2021_zipcode_file = "assets/data/danger_building_data_2021_pivot.csv"
data2022_zipcode_file = "assets/data/danger_building_data_2022_pivot.csv"
data2023_zipcode_file = "assets/data/danger_building_data_2023_pivot.csv"
data2024_zipcode_file = "assets/data/danger_building_data_2024_pivot.csv"
data2025_zipcode_file = "assets/data/danger_building_data_2025_pivot.csv"


data2021_zipcode = backend.create_df(data2021_zipcode_file)
data2022_zipcode = backend.create_df(data2022_zipcode_file)
data2023_zipcode = backend.create_df(data2023_zipcode_file)
data2024_zipcode = backend.create_df(data2024_zipcode_file)
data2025_zipcode = backend.create_df(data2025_zipcode_file)

data2021_file = "assets/data/danger_building_data_2021.csv"
data2022_file = "assets/data/danger_building_data_2022.csv"
data2023_file = "assets/data/danger_building_data_2023.csv"
data2024_file = "assets/data/danger_building_data_2024.csv"
data2025_file = "assets/data/danger_building_data_2025.csv"


data2021 = backend.create_df(data2021_file)
data2022 = backend.create_df(data2022_file)
data2023 = backend.create_df(data2023_file)
data2024 = backend.create_df(data2024_file)
data2025 = backend.create_df(data2025_file)


# divide pages into columns format
col1, col2 = st.columns(2)
with col1:
    #Buttons to get input from user
    with st.container(horizontal=True):
        action = st.menu_button("Year", options=["2021", "2022", "2023", "2024", "2025"])
        sort = st.menu_button("Sort", options=["Zip Code", "Case Number"])

    #Check the input and display data chart
    if action == "2021":
        mean = round(data2021_zipcode["COUNT of zipcode"].mean())
        median = round(data2021_zipcode["COUNT of zipcode"].median())
        range = data2021_zipcode["COUNT of zipcode"].max() - data2021_zipcode["COUNT of zipcode"].min()

        st.subheader("Case Number in 2021")
        if sort == "Zip Code":
            st.bar_chart(data2021_zipcode, x = "zipcode", y="COUNT of zipcode") 
        else:
            st.bar_chart(data2021_zipcode, x = "zipcode", y="COUNT of zipcode", sort= "-COUNT of zipcode")
    elif action == "2022":
        mean = round(data2022_zipcode["COUNT of zipcode"].mean())
        median = round(data2022_zipcode["COUNT of zipcode"].median())
        range = data2022_zipcode["COUNT of zipcode"].max() - data2021_zipcode["COUNT of zipcode"].min()

        st.subheader("Case Number in 2022")
        if sort == "Zip Code":
            st.bar_chart(data2022_zipcode, x = "zipcode", y="COUNT of zipcode") 
        else:
            st.bar_chart(data2022_zipcode, x = "zipcode", y="COUNT of zipcode", sort= "-COUNT of zipcode")
    elif action == "2023":
        mean = round(data2023_zipcode["COUNT of zipcode"].mean())
        median = round(data2023_zipcode["COUNT of zipcode"].median())
        range = data2023_zipcode["COUNT of zipcode"].max() - data2021_zipcode["COUNT of zipcode"].min()

        st.subheader("Case Number in 2023")
        if sort == "Zip Code":
            st.bar_chart(data2023_zipcode, x = "zipcode", y="COUNT of zipcode") 
        else:
            st.bar_chart(data2023_zipcode, x = "zipcode", y="COUNT of zipcode", sort= "-COUNT of zipcode")
    elif action == "2024":
        mean = round(data2024_zipcode["COUNT of zipcode"].mean())
        median = round(data2024_zipcode["COUNT of zipcode"].median())
        range = data2024_zipcode["COUNT of zipcode"].max() - data2021_zipcode["COUNT of zipcode"].min()

        st.subheader("Case Number in 2024")
        if sort == "Zip Code":
            st.bar_chart(data2024_zipcode, x = "zipcode", y="COUNT of zipcode") 
        else:
            st.bar_chart(data2024_zipcode, x = "zipcode", y="COUNT of zipcode", sort= "-COUNT of zipcode")
    elif action == "2025":
        mean = round(data2025_zipcode["COUNT of zipcode"].mean())
        median = round(data2025_zipcode["COUNT of zipcode"].median())
        range = data2025_zipcode["COUNT of zipcode"].max() - data2021_zipcode["COUNT of zipcode"].min()

        st.subheader("Case Number in 2025")
        if sort == "Zip Code":
            st.bar_chart(data2025_zipcode, x = "zipcode", y="COUNT of zipcode") 
        else:
            st.bar_chart(data2025_zipcode, x = "zipcode", y="COUNT of zipcode", sort= "-COUNT of zipcode")
    else:
        mean = round(data2021_zipcode["COUNT of zipcode"].mean())
        median = round(data2021_zipcode["COUNT of zipcode"].median())
        range = data2021_zipcode["COUNT of zipcode"].max() - data2021_zipcode["COUNT of zipcode"].min()

        st.subheader("Case Number in 2021")
        if sort == "Zip Code":
            st.bar_chart(data2021_zipcode, x = "zipcode", y="COUNT of zipcode")
        else:
            st.bar_chart(data2021_zipcode, x = "zipcode", y="COUNT of zipcode", sort= "-COUNT of zipcode")

    #display measures
    mean_col, median_col, range_col = st.columns(3)
    mean_col.metric("Mean", str(mean))
    median_col.metric("Median", str(median))
    range_col.metric("Range", str(range))

#chart text
with col2:
    st.subheader("This chart breaks down the dangerous building records by ZIPcode. Use the (Year) to show data for each year, it also can be sorted by zipcode or case number with (Sort). :yellow-background[All data is based on records of 311, it may not show the exact number.]")


#another columns below the first
col3, col4 = st.columns(2)

#text
with col3:
    st.subheader("In Philadelphia, the three areas South, Southwest, and the central have recorded the most cases of dangerous buildings. Population may be one of the reasons for this trend. However, these areas should be noticed to fix or remove to keep citizens safe. You can use your mouse to drag around and zoom in and out to explore this map. :yellow-background[Dots on the map might not show the exact location.]")

#display the map based on input
with col4:
    if action =="2021":
        st.subheader("Map for 2021")
        st.map(data2021, alt="Sample points", latitude="lat", longitude="lon")
    elif action == "2022":
        st.subheader("Map for 2022")
        map_data = data2022.dropna(subset=["lat", "lon"])
        st.map(map_data, alt="Sample points", latitude="lat", longitude="lon")

    elif action == "2023":
        st.subheader("Map for 2023")
        map_data = data2023.dropna(subset=["lat", "lon"])
        st.map(map_data, alt="Sample points", latitude="lat", longitude="lon")
    elif action == "2024":
        st.subheader("Map for 2024")
        map_data = data2024.dropna(subset=["lat", "lon"])
        st.map(map_data, alt="Sample points", latitude="lat", longitude="lon")
    elif action == "2025":
        st.subheader("Map for 2025")
        st.text("No map data for 2025")
    else:
        st.subheader("Map for 2021")
        st.map(data2021, alt="Sample points", latitude="lat", longitude="lon")



