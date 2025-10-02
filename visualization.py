# --- Part 3: Data Analysis and Visualization ---

import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
from collections import Counter
import re
import numpy as np # Used for consistency and potential future use

# Load the cleaned data (important if running this script separately)
try:
    df_cleaned = pd.read_csv('cleaned_metadata.csv')
    # Re-convert time/year columns for safety
    df_cleaned['publish_time'] = pd.to_datetime(df_cleaned['publish_time'], errors='coerce', utc=True)
    df_cleaned['year'] = df_cleaned['year'].dropna().astype(int) 
    print("Cleaned Data Loaded for Analysis.")
except FileNotFoundError:
    print("ERROR: 'cleaned_metadata.csv' not found. Run Part 1 & 2 first to create it.")
    exit()

# Filter out rows where year is missing (NaT) for analysis
df_analysis = df_cleaned.dropna(subset=['year']).copy()


## 1. Perform Basic Analysis

# 1.1. Count papers by publication year
papers_by_year = df_analysis['year'].value_counts().sort_index()
print("\n--- Papers by Publication Year ---")
print(papers_by_year)

# 1.2. Identify top journals
top_journals = df_analysis[df_analysis['journal'] != 'Unknown Journal']['journal'].value_counts().head(10)
print("\n--- Top 10 Publishing Journals ---")
print(top_journals)

# 1.3. Find most frequent words in titles (using simple word frequency)
all_titles = ' '.join(df_analysis['title'].tolist())
words = re.findall(r'\b\w+\b', all_titles.lower())

# Define common stopwords for filtering
stopwords = set([
    'the', 'and', 'of', 'in', 'a', 'for', 'with', 'on', 'is', 'an', 'as', 'by', 
    'that', 'from', 'to', 'this', 'or', 'study', 'report', 'review', 'case', 
    'new', 'sars', 'cov', '2', 'covid', '19' # Added common COVID terms as stopwords
])
filtered_words = [word for word in words if word not in stopwords and len(word) > 2]

word_counts = Counter(filtered_words)
print("\n--- Top 20 Most Frequent Words in Titles ---")
print(word_counts.most_common(20))


## 2. Create Visualizations

plt.style.use('seaborn-v0_8-whitegrid')

# 2.1. Plot number of publications over time
plt.figure(figsize=(10, 6))
papers_by_year.plot(kind='bar', color='darkslategray')
plt.title('Number of Publications Over Time', fontsize=16)
plt.xlabel('Publication Year', fontsize=12)
plt.ylabel('Number of Papers', fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 2.2. Create a bar chart of top publishing journals
plt.figure(figsize=(12, 8))
top_journals.sort_values(ascending=True).plot(kind='barh', color='darkorange')
plt.title('Top 10 Publishing Journals', fontsize=16)
plt.xlabel('Number of Papers', fontsize=12)
plt.ylabel('Journal Name', fontsize=12)
plt.tight_layout()
plt.show()

# 2.3. Generate a word cloud of paper titles
wordcloud = WordCloud(
    width=1000, 
    height=500, 
    background_color='white', 
    colormap='viridis'
).generate_from_frequencies(word_counts)

plt.figure(figsize=(12, 6))
plt.imshow(wordcloud, interpolation='bilinear')
plt.title('Word Cloud of Paper Titles', fontsize=18)
plt.axis('off')
plt.show()

# 2.4. Plot distribution of paper counts by source
source_counts = df_analysis['source_x'].value_counts()
plt.figure(figsize=(8, 8))
plt.pie(
    source_counts, 
    labels=source_counts.index, 
    autopct='%1.1f%%', 
    startangle=90, 
    wedgeprops={'edgecolor': 'black'}
)
plt.title('Distribution of Papers by Source', fontsize=16)
plt.legend(loc='lower left', bbox_to_anchor=(1.0, 0.5))
plt.tight_layout()
plt.show()