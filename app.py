#%% IMPORTS
import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#%% 1. TITLE AND SUBHEADER
st.title("Data Analisys")
st.subheader("Data Analisys using Python & Streamlit")

#%% 2. UPLOAD DATASET
upload = st.file_uploader("Upload Your Dataset (in .csv format)")

if upload is not None:
    data = pd.read_csv(upload)

#%% 3.SHOW DATASET
if upload is not None:
    if st.checkbox("Preview Dataset"):
        if st.button("Head"):
            st.write(data.head())
        if st.button("Tail"):
            st.write(data.tail())

#%% 4.CHECK DATATYPE OF EACH COLUMN
    if st.checkbox("DataType for Each Column"):
        st.text("DataTypes")
        st.write(data.dtypes)

#%% 5. FIND SHAPE OF OUR DATASET (NUMBER OF ROWS AND NUMBER OF COLUMNS)
    data_shape = st.radio("What Dimension Do You Want To Check", ("Rows", "Columns"))

    if data_shape == "Rows":
        st.text("Number of Rows")
        st.write(data.shape[0])
    elif data_shape == "Columns":
        st.text("Number of Columns")
        st.write(data.shape[1])

#%% 6. FIND NULL VALUES IN THE DATASET
    test = data.isnull().values.any()
    if test == True:
        if st.checkbox("Null Values In The Dataset"):
            sns.heatmap(data.isnull())
            st.pyplot(plt)
    else:
        st.success("Congrats!!! No Missing Values In The Dataset")

#%% 7. FIND DUPLICATE VALUES IN THE DATASET
    test = data.duplicated().any()
    if test == True:
        st.warning("This Dataset Contains Some Duplicated Values")
        dup = st.selectbox("Do You Want To Remove Duplicated Data?", ("Select One", "Yes", "No"))

        if dup == "Yes":
            data = data.drop_duplicates()
            st.text("Duplicated Values Were Removed")
        elif dup == "No":
            st.text("No Duplicated Values Were Removed")

#%% 8. GET OVERALL STATISTICS
    if st.checkbox("Summary of The Dataset"):
        st.write(data.describe(include="all"))

#%% 9. ABOUT SECTION
if st.button("About App"):
    st.text("Built With Streamlit")
    st.text("Thanks To Streamlit")

#%% 10. BY
if st.checkbox("By"):
    st.success("XemaPache")