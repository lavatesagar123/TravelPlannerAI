import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import CountVectorizer
import os

DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'destinations.csv')

def recommend_destinations(user_interest):
    df = pd.read_csv(DATA_PATH)
    cv = CountVectorizer(stop_words='english')
    matrix = cv.fit_transform(df['tags'].fillna(''))
    similarity = cosine_similarity(matrix)

    # try to match by interest string in tags
    matches = df[df['tags'].str.contains(user_interest, case=False, na=False)]
    if len(matches) == 0:
        # fallback: return top-rated destinations
        return df.sort_values('rating', ascending=False).head(5)['destination'].tolist()

    idx = matches.index[0]
    similar_indices = similarity[idx].argsort()[-6:-1][::-1]
    recommendations = df.iloc[similar_indices]['destination'].tolist()
    return recommendations
