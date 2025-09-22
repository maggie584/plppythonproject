from collections import Counter
import re

words = " ".join(df['title'].dropna()).lower()
words = re.findall(r'\b[a-z]{4,}\b', words)  # words >= 4 letters
word_freq = Counter(words).most_common(20)

# Plot
plt.bar(*zip(*word_freq))
plt.xticks(rotation=45)
plt.title("Most Frequent Words in Titles")
plt.show()