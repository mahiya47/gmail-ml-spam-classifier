import os
import sys
import logging
import datetime
from random import randint
import joblib
from gmail import Gmail
from helper_functions import get_current_directory

if __name__ == '__main__':
    mail = Gmail('your.email@gmail.com', 'your16charapppassword')
    result, data = mail.get_unread_emails()

    if not result == 'OK':
        print('No unread emails found.')
        sys.exit(0)

    if len(data) > 20:
        data = data[-20:]

    path = get_current_directory()
    clf = joblib.load(os.path.join(path, 'model', 'naive_bayes.sav'))
    vectorizer = joblib.load(os.path.join(path, 'model', 'tf_idf.sav'))

    dt = datetime.datetime.now()
    log_dir = os.path.join(path, 'logs')
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    log_file = os.path.join(log_dir, f"{dt.year}{dt.month}{dt.day}-{randint(0, 10000)}.txt")
    logging.basicConfig(filename=log_file, level=logging.INFO, format='%(message)s')
    logging.info('Starting...')

    for uid in data:
        email_dict = mail.parse_email(uid)
        content = [str(email_dict['Subject']) + '\n' + str(email_dict['Body'])]

        features = vectorizer.transform(content)
        pred = clf.predict(features)

        if pred[0] == 1:
            mov = mail.move_email(uid, 'Inbox', '[Gmail]/Spam')
            if mov == 'OK':
                console_message = f"Spam detected & moved -> UID: {uid} | Subject: {email_dict['Subject']}"
                log_message = 'Following email moved to spam:\nuid: ' + str(uid) + '\nSubject: ' + str(email_dict['Subject']) + '\nContent: ' + str(email_dict['Body']) + '\n----------------------------------'
                print(console_message)
                logging.info(log_message)

    print('Program Ended')
    logging.info('Ended.')