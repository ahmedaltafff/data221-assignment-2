import string

file = open(file = "sample-file.txt",mode = "r")
text = file.readlines()
groups = {}
normalized_list = []

line_number = 1

for line in text:
    original = line.strip()
    if original != "":

      clean = original.lower()
      clean = clean.replace(" ", "")

      for c in string.punctuation:
        clean = clean.replace(c, "")
      normalized_list.append((line_number, clean))

      if clean in groups:
        groups[clean].append((line_number,original))
      else:
        groups[clean] = [(line_number , original)]
    line_number += 1
print("After converting to lowercase and  removing whitespaces and punctuation:")
for num,clean in normalized_list:
    print(num, "-->", clean)
print()


duplicates = []

for key in groups:
    if len(groups[key])>1:
        duplicates.append(groups[key])

print("Number of near duplicate sets:", len(duplicates))

print()

shown = 0

for groups in duplicates:
    if shown < 2:
        print("Set", shown +1,":")
        for line_number,text in groups:
            print("line", line_number, ":", text)

        print()
        shown +=1

