from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)

# Load movie data
movies_dict = pickle.load(open('movies.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)

# Load similarity matrix
similarity = pickle.load(open('similarity.pkl', 'rb'))


def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]

    movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []

    for i in movie_list:
        recommended_movies.append(movies.iloc[i[0]].title)

    return recommended_movies


@app.route('/', methods=['GET', 'POST'])
def home():
    recommendations = []

    if request.method == 'POST':
        movie_name = request.form['movie']
        recommendations = recommend(movie_name)

    movie_list = movies['title'].values

    return render_template(
        'index.html',
        movie_list=movie_list,
        recommendations=recommendations
    )


if __name__ == '__main__':
    app.run(debug=True)