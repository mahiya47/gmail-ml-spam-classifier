import os
import joblib
from pandas import DataFrame
from string import punctuation
from sklearn.utils import shuffle
from spacy.lang.en.stop_words import STOP_WORDS
from sklearn.feature_extraction.text import TfidfVectorizer

def get_current_directory():
    return os.path.dirname(os.path.realpath(__file__))

def get_stopwords():
    custom_stopwords = ['sourabh', 'mahiya', 'sourabhmahiya47@gmail.com', '\\r', '\\n']
    stopwords = STOP_WORDS.union(set(punctuation)).union(set(custom_stopwords))
    return [x.lower() for x in list(stopwords)]

def get_dataset(encoding_dict):
    data = []
    encoded_data = []
    cdir = os.path.join(get_current_directory(), 'data')
    for root, dirs, files in os.walk(cdir):
        for file in files:
            folder = os.path.basename(root)
            file_path = os.path.join(root, file)
            with open(file_path, 'r', encoding='utf8') as f:
                content = str(f.read()).lower()
            data.append([folder, content])

    for record in data:
        try:
            label = encoding_dict[record[0]]
            encoded_data.append([label, record[1]])
        except Exception:
            encoded_data.append(record)

    encoded_data = shuffle(encoded_data)
    df = DataFrame()
    df['text'] = [element[1] for element in encoded_data]
    df['label'] = [element[0] for element in encoded_data]
    return df

def feature_extraction(corpus):
    vectorizer = TfidfVectorizer(stop_words=get_stopwords())
    features = vectorizer.fit_transform(corpus).toarray()
    path = os.path.join(get_current_directory(), 'model', 'tf_idf.sav')
    joblib.dump(vectorizer, path)
    return features