# Install dependencies as needed:
# pip install kagglehub[pandas-datasets]
import kagglehub
from kagglehub import KaggleDatasetAdapter


# Set the path to the file you'd like to load (the one you had trouble with)
file_path = "metadata.csv" 
# This should match the file name in the dataset

# Load the latest version
df = kagglehub.load_dataset(
    KaggleDatasetAdapter.PANDAS,
    "allen-institute-for-ai/CORD-19-research-challenge",
    file_path,
    # You can add the efficient loading parameters here:
    pandas_kwargs={'usecols': ['cord_uid', 'title', 'abstract', 'authors', 'journal', 'publish_time', 'source_x']}
)

print("First 5 records:", df.head())