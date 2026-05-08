import pandas as pd
import pickle

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

print("Loading datasets...")

# Load datasets
movies = pd.read_csv("C:\\Users\\vishal\\Desktop\\movie recommende\\tmdb_5000_movies.csv")
credits = pd.read_csv("C:\\Users\\vishal\\Desktop\\movie recommende\\tmdb_5000_credits.csv")

print("Datasets loaded")

# Merge datasets
movies = movies.merge(credits, on='title')

print("Datasets merged")

# Select required columns
movies = movies[['movie_id', 'title', 'overview']]

# Remove null values
movies.dropna(inplace=True)

print("Creating tags...")

# Create tags column
movies['tags'] = movies['overview']

print("Converting text to vectors...")

# Convert text into vectors
cv = CountVectorizer(max_features=5000, stop_words='english')

vectors = cv.fit_transform(movies['tags']).toarray()

print("Calculating similarity matrix...")

# Calculate cosine similarity
similarity = cosine_similarity(vectors)

print("Saving trained model...")

# Save model files
pickle.dump(movies.to_dict(), open('movies.pkl', 'wb'))
pickle.dump(similarity, open('similarity.pkl', 'wb'))

print("Training Completed Successfully")