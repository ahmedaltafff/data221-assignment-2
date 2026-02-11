def find_lines_containing(filename,keyword):
    results = []

    file = open(filename, "r")

    line_number = 1

    for line in file:
        if keyword.lower() in line.lower():
            results.append((line_number,line.strip()))
        line_number +=1

    file.close()
    return results

matches = find_lines_containing("sample-file.txt","lorem")

print("Total matches:", len(matches))

print("First 3 matches:")
for i in range(min(3, len(matches))):
    print(matches[i])
