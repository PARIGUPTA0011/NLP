import re
import nltk

nltk.download('stopwords')
stopwords = nltk.corpus.stopwords.words('english')

def clean(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z ]','',text)
    words = text.split()
    words = [w for w in words if w not in stopwords]
    return " ".join(words)