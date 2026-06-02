from gmail import Gmail
import os
import re
import helper_functions

def download_emails(label):
    cdir = helper_functions.get_current_directory()
    if label.find('/') > 0:
        folder = label[label.find('/') + 1 :].lower()
    else:
        folder = label.lower()

    target_dir = os.path.join(cdir, 'data', folder)
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)

    mail.select_folder(label, True)
    result, data = mail.get_all_emails()

    if not result == 'OK':
        exit(1)

    if len(data) > 50:
        data = data[-50:]

    print('Starting Download.')
    for uid in data:
        dict = mail.parse_email(uid)
        subject = dict['Subject']
        subject = re.sub('[^a-zA-Z ]', '', subject)
        if len(subject) > 50:
            subject = subject[:50]
        file = os.path.join(target_dir, subject + '.txt')
        with open(file, 'w', encoding='utf-8') as f:
            body = subject + '\n' + str(dict['Body'])
            f.write(body)

    print('Downloaded ' + str(len(data)) + ' ' + folder + ' emails.')
    print('------------------------------')

if __name__ == '__main__':
    mail = Gmail('your.email@gmail.com', 'your16charapppassword')
    download_emails('[Gmail]/Spam')
    download_emails('Inbox')