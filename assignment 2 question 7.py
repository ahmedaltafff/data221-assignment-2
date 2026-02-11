from bs4 import BeautifulSoup
import requests
wiki_page_html = requests.get("https://en.wikipedia.org/wiki/Data_science",headers={"User-Agent": "Mozilla/5.0"}).text
parsed_html_document= BeautifulSoup(wiki_page_html,"html.parser")
page_title = parsed_html_document.title.text.strip()
print("Page Title:")
print(page_title)
print()

content_div = parsed_html_document.find("div", id="mw-content-text")
all_paragraph_elements = content_div.find_all("p")
first_valid_paragraph =("")

for p in all_paragraph_elements:
    paragraph_text = p.text.strip()

    if len(paragraph_text) >= 50:
        first_valid_paragraph= paragraph_text
        break
print("First paragraph(50 characters):")
print(first_valid_paragraph)
