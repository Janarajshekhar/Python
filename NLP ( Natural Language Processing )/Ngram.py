import nltk
from nltk.util import ngrams
from nltk.tokenize import word_tokenize

text = "Natural Language Processing is an interesting field."

tokens = word_tokenize(text)

n = int(input("Enter the value of N: "))

ngram_list = list(ngrams(tokens, n))

print(f"\n{n}-grams:")
for gram in ngram_list:
    print(gram)