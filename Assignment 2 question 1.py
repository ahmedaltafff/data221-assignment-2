import string

file = open(file = "sample-file.txt",mode = "r")
text = file.read()
tokens = text.split()

clean_words = []
for word in tokens :
    word = word.lower()
    word = word.strip(string.punctuation)
    if len(word)>=2:
        clean_words.append(word)

counts ={}
for word in clean_words:
  if word in counts:
      counts[word] += 1
  else:
      counts[word] = 1
top_10_words = []
for i in range(10):

    max_word = ""
    max_counts = 0

    for word in counts:
        if counts[word] > max_counts:
            max_counts = counts[word]
            max_word = word
    top_10_words.append((max_word,max_counts))

    counts[max_word] = 0
for word, count in top_10_words:
    print(f"{word} --> {count}")



