import nltk
from nltk.util import bigrams
from nltk.probability import FreqDist

# Input text
text = "I love Python. I love NLP. Python is easy."

# Convert text into lowercase words
words = text.lower().replace(".", "").split()

# Generate bigrams
bigram_list = list(bigrams(words))

print("Original Words:")
print(words)

print("\nBigrams:")
print(bigram_list)

# Calculate bigram frequency
bigram_freq = FreqDist(bigram_list)

print("\nBigram Frequency:")
for bigram, freq in bigram_freq.items():
    print(bigram, ":", freq)

# Calculate bigram probability
print("\nBigram Probability:")
for bigram, freq in bigram_freq.items():
    probability = freq / words.count(bigram[0])
    print(bigram, ":", round(probability, 2))