import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import streamlit as st
Dashboard=pd.read_csv ("2015.csv")
Dashboard=Dashboard.dropna ()
Dashboard=Dashboard.drop_duplicates ()
st.title ("A dashboard showing the most happiest countries of the World")
st.sidebar.title("Controls")
Rio=st.sidebar.selectbox ("Select your region.",Dashboard["Region"].unique())
Frontspace=Dashboard[Dashboard["Region"]==Rio]
st.dataframe(Dashboard)
Column1,Column2=st.columns(2)
with Column1:
    plt.figure ()
    plt.scatter (Dashboard["Happiness Rank"],Dashboard["Happiness Score"])
    plt.xlabel("Happiness Rank")
    plt.ylabel ("Happinness Score")
    st.pyplot(plt)
with Column2:
    plt.figure()
    plt.hist (Dashboard["Economy (GDP per Capita)"],bins=10)
    plt.xlabel("Economy")
    plt.ylabel("Count")
    plt.title("Distribution of Economy")
    st.pyplot (plt)
Column3,Column4=st.columns (2)
BackslashN=Dashboard["Region"].value_counts ().head (5)
with Column3:
    plt.figure ()
    plt.pie (BackslashN,labels=BackslashN.index,autopct="%1.1f%%")
    plt.title ("A pie chart showing the regions of the most happiest countries of the World")
    st.pyplot(plt)
with Column4:
    plt.figure()
    plt.bar(Dashboard["Country"],Dashboard["Health (Life Expectancy)"])
    plt.xlabel("Country")
    plt.ylabel("Health (Life Expectancy)")
    plt.title ("A bar chart showing the Country of Families and their Health")
    st.pyplot(plt)