#streamlit_app.py

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
from collections import Counter
import re
# import os # Uncomment if needed for path manipulations

# --- Configuration and Data Loading ---

st.set_page_config(page_title="CORD-19 Data Explorer", layout="wide")

# Use st.cache_data to load the data once and improve performance
@st.cache_data
def load_data(file_path='cleaned_metadata.csv'):
    """Loads cleaned data and prepares it for the app."""
    try:
        df = pd.read_csv(file_path)
        # Ensure 'year' is present and an integer
        df['year'] = df['year'].dropna().astype(int)
        df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce', utc=True)
        return df
    except FileNotFoundError:
        st.error(f"File not found: {file_path}. Please run Parts 1 & 2 first to create it.")
        st.stop()
    except Exception as e:
        st.error(f"Error loading or processing data: {e}")
        st.stop()

df = load_data()


# --- Streamlit App Layout ---

st.title("🔬 CORD-19 Data Explorer: COVID-19 Research Analysis")
st.markdown("Interactive dashboard exploring publication trends and key topics in COVID-19 research.")


# --- Sidebar and Interactive Widgets ---
st.sidebar.header("Filter Data")

min_year = int(df['year'].min())
max_year = int(df['year'].max())

# 1. Year Slider
year_range = st.sidebar.slider(
    "Select Year Range:",
    min_value=min_year,
    max_value=max_year,
    value=(2020, max_year)
)

# Filter data based on the selected year range
df_filtered = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

st.sidebar.info(f"Showing **{len(df_filtered):,}** papers from **{year_range[0]}** to **{year_range[1]}**.")

# --- Helper function for Word Cloud ---
@st.cache_data
def generate_word_counts(data):
    """Generates word frequency from titles."""
    all_titles = ' '.join(data['title'].tolist())
    words = re.findall(r'\b\w+\b', all_titles.lower())
    
    # Define common stopwords (must match Part 3)
    stopwords = set([
        'the', 'and', 'of', 'in', 'a', 'for', 'with', 'on', 'is', 'an', 'as', 'by', 
        'that', 'from', 'to', 'this', 'or', 'study', 'report', 'review', 'case', 
        'new', 'sars', 'cov', '2', 'covid', '19' 
    ])
    filtered_words = [word for word in words if word not in stopwords and len(word) > 2]
    return Counter(filtered_words)

# --- Main Content Columns ---
col1, col2 = st.columns(2)

# Plot 1: Publications Over Time
with col1:
    st.subheader("Publications by Year")
    papers_by_year = df_filtered.groupby('year')['cord_uid'].count()
    
    fig1, ax1 = plt.subplots(figsize=(8, 5))
    papers_by_year.plot(kind='bar', ax=ax1, color='darkslategray')
    ax1.set_title(f'Publications from {year_range[0]} to {year_range[1]}')
    ax1.set_xlabel('Publication Year')
    ax1.set_ylabel('Number of Papers')
    plt.xticks(rotation=0)
    st.pyplot(fig1)

# Plot 2: Top Publishing Journals
with col2:
    st.subheader("Top 10 Publishing Journals")
    top_journals = df_filtered[df_filtered['journal'] != 'Unknown Journal']['journal'].value_counts().head(10)
    
    fig2, ax2 = plt.subplots(figsize=(8, 5))
    top_journals.sort_values(ascending=True).plot(kind='barh', ax=ax2, color='darkorange')
    ax2.set_title('Top Journals in Selected Period')
    ax2.set_xlabel('Number of Papers')
    ax2.set_ylabel('Journal Name')
    st.pyplot(fig2)

# --- Visualization 3: Word Cloud ---
st.subheader("Word Cloud of Paper Titles")
word_counts = generate_word_counts(df_filtered)

if word_counts:
    wordcloud = WordCloud(
        width=1000, 
        height=400, 
        background_color='white', 
        colormap='magma'
    ).generate_from_frequencies(word_counts)
    
    fig3, ax3 = plt.subplots(figsize=(10, 5))
    ax3.imshow(wordcloud, interpolation='bilinear')
    ax3.axis('off')
    st.pyplot(fig3)
else:
    st.markdown("Insufficient data for Word Cloud generation in the selected range.")


# --- Display Sample Data ---
st.subheader("Sample of Filtered Data")
st.dataframe(
    df_filtered[['title', 'authors', 'journal', 'year', 'abstract_word_count']].head(15),
    use_container_width=True
)