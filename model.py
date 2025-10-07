import pickle
import sklearn

with open('models/spotify_genres_pred_model.pkl', 'rb') as f:
    bundle = pickle.load(f)

model = bundle['model']
vectorizer = bundle['vectorizer']
label_encoder = bundle['label_encoder']

def predict_genre(song_name, artist_name):
    text = song_name + ' ' + artist_name
    vector = vectorizer.transform([text])
    pred = model.predict(vector)

    return str(label_encoder.inverse_transform(pred)[0]).upper()

