#Open the file and read all text inside
with open('Word_Frequency/Data/sherloque.txt', 'r', encoding='utf-8') as file:
    text = file.read()
    import string

#Convert all text to lowercase
    text = text.lower()

#Remove punctuation
    for char in string.punctuation:
        text = text.replace(char, "")

#Split into a list of words
words = text.split()

#Creates dictionary for counting word frequency
word_freq = {}
for word in words:
    word_freq[word] = word_freq.get(word, 0) + 1

#Prints top 10 words from sorted dictionary
sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
print("Top 10 most common words: ")
for word, count in sorted_words[:10]:
    print(f"{word}: {count}")


