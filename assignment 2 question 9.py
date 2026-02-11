from bs4 import BeautifulSoup
import requests
import csv
html = requests.get("https://en.wikipedia.org/wiki/Machine_learning", headers = {"User-Agent":"Mozilla/5.0"}).text
soup = BeautifulSoup(html, "html.parser")
content = soup.find("div", id ="mw-content-text")

table = content.find("table")
rows = table.find_all("tr")

headers = []
th_tags = rows[0].find_all("th")

if len(th_tags)> 0:
    for th in th_tags:
        headers.append(th.text.strip())
else:
    columns = rows[1].find_all("td")
    for i in range(len(columns)):
        headers.append("col"+str(i + 1))

file = open("wiki_table.csv","w")
file.write(",".join(headers) + "\n")

for row in rows[1:]:
    columns = row.find_all("td")
    data = []

    for col in columns :
        data.append(col.text.strip())

        while len(data) < len(headers):
         data.append("")

        file.write(",".join(data) +"\n")
file.close()
print("saved to wiki_table.csv")

