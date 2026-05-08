import pandas as pd
import pickle
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load datasets
movies = pd.read_csv('C:\\Users\\vishal\\Desktop\\movie recommende\\tmdb_5000_movies.csv')
credits = pd.read_csv('C:\\Users\\vishal\\Desktop\\movie recommende\\tmdb_5000_credits.csv')

# Merge datasets
movies = movies.merge(credits, on='title')

# Select required columns
movies = movies[['movie_id', 'title', 'overview']]

# Remove null values
movies.dropna(inplace=True)

# Create tags column
movies['tags'] = movies['overview']

# Convert text into vectors
cv = CountVectorizer(max_features=5000, stop_words='english')
vector = cv.fit_transform(movies['tags']).toarray()

# Calculate similarity
similarity = cosine_similarity(vector)

# Save model files
pickle.dump(movies.to_dict(), open('movies.pkl', 'wb'))
pickle.dump(similarity, open('similarity.pkl', 'wb'))

print('Model Created Successfully')