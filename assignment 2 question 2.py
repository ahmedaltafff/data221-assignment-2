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


bigrams = []

for i in range(len(clean_words)-1):
    pair = clean_words[i] + " " + clean_words[i +1]
    bigrams.append(pair)
bigram_counts ={}
for bg in bigrams:
     if bg in bigram_counts:
         bigram_counts[bg] += 1
     else:
         bigram_counts[bg] =1

pairs = list(bigram_counts.items())

new_pairs = []
for bg,count in pairs:
    new_pairs.append((count,bg))

new_pairs.sort()
for i in range(len(new_pairs)-1,len(new_pairs)-6,-1):
    count, bg = new_pairs[i]
    print(f"{bg} --> {count}")



