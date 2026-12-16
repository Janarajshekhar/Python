from collections import Counter

sentences = [
    "I like NLP",
    "I like Python",
    "I study NLP",
    "I study Python"
]

words = " ".join(sentences).lower().split()

trigrams = list(zip(words[:-2], words[1:-1], words[2:]))

trigram_counts = Counter(trigrams)
total_trigrams = len(trigrams)

trigram_prob = {}

for trigram, count in trigram_counts.items():
    trigram_prob[trigram] = count / total_trigrams

print("Trigram Word Probabilities:")

for trigram, prob in trigram_prob.items():
    print(f"{trigram} : {round(prob, 4)}")
