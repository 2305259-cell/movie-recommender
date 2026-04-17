import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Simple movie data (no need to download dataset now)
data = {
    "title": ["Avengers", "Iron Man", "Thor", "Titanic", "Notebook"],
    "genres": ["Action", "Action", "Action", "Romance", "Romance"]
}

movies = pd.DataFrame(data)

tfidf = TfidfVectorizer()
vectors = tfidf.fit_transform(movies['genres'])

similarity = cosine_similarity(vectors)

def recommend(movie_name):
    movie_index = movies[movies['title'] == movie_name].index[0]
    distances = similarity[movie_index]

    movie_list = sorted(list(enumerate(distances)),
                        reverse=True,
                        key=lambda x: x[1])[1:3]

    result = []
    for i in movie_list:
        result.append(movies.iloc[i[0]].title)

    return result