from bs4 import BeautifulSoup
import requests
wiki_page_html = requests.get("https://en.wikipedia.org/wiki/Data_science",headers ={"User-Agent": "Mozilla/5.0"}).text
parsed_html_document = BeautifulSoup(wiki_page_html,"html.parser")

content_div = parsed_html_document.find("div",id = "mw-content-text")
all_headings = content_div.find_all("h2")
exclude_words = ["References","External links","See also","Notes"]
file = open("headings.txt","w")

for h in all_headings:
    heading_text = h.text.strip()

    heading_text = heading_text.replace("[edit]","").strip()
    if(
        "References" not in heading_text and
        "External links" not in heading_text and
        "See also" not in heading_text and
        "Notes" not in heading_text
    ):
        file.write(heading_text+ "\n")
file.close()
print("Heading saved to headings.txt")

