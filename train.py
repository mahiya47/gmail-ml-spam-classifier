import joblib
import os
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import RepeatedKFold
from helper_functions import get_dataset, feature_extraction, get_current_directory

if __name__ == '__main__':
    encoding_dict = {'ham': 0, 'spam': 1, 'inbox': 0}
    dataset = get_dataset(encoding_dict)
    print('Extracting text features.')
    label = dataset['label'].values.tolist()
    features = feature_extraction(dataset['text'].values.tolist())

    clf = MultinomialNB()
    score = []
    rkf = RepeatedKFold(n_splits=5, n_repeats=2, random_state=20)
    for train, test in rkf.split(features, label):
        x_train = [features[index] for index in train]
        x_test = [features[index] for index in test]
        y_train = [label[index] for index in train]
        y_test = [label[index] for index in test]
        clf.fit(x_train, y_train)
        result = clf.score(x_test, y_test)
        score.append(result)

    path = os.path.join(get_current_directory(), 'model', 'naive_bayes.sav')
    joblib.dump(clf, path)
    print('Training complete. Model has been saved.')
    print('Mean accuracy score: ' + str(sum(score) / len(score)))