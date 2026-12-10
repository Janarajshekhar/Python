bigram_freq = FreqDist(bigram_list)

print("\nBigram Frequency:")
for bigram, freq in bigram_freq.items():
    print(bigram, ":", freq)

# Calculate bigram probability
print("\nBigram Probability:")
for bigram, freq in bigram_freq.items():
    probability = freq / words.count(bigram[0])
    print(bigram, ":", round(probability, 2))