import json
import urllib.parse
import requests
from bs4 import BeautifulSoup

BASE_URL = "http://quotes.toscrape.com"


def scrape_quotes_and_authors():
    quotes_data = []
    authors_data = []
    scraped_authors_names = set()

    current_page = "/page/1/"

    print("Початок скрапінгу сайту...")

    while current_page:

        url = urllib.parse.urljoin(BASE_URL, current_page)
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")

      
        quote_elements = soup.find_all("div", class_="quote")

        for element in quote_elements:

            quote_text = element.find("span", class_="text").text

      
            author_name = element.find("small", class_="author").text

        
            tags_elements = element.find_all("a", class_="tag")
            tags = [tag.text for tag in tags_elements]

           
            quotes_data.append(
                {"tags": tags, "author": author_name, "quote": quote_text}
            )

            if author_name not in scraped_authors_names:
                scraped_authors_names.add(author_name)

                
                author_link = element.find("a")["href"]
                author_url = urllib.parse.urljoin(BASE_URL, author_link)

                
                author_response = requests.get(author_url)
                author_soup = BeautifulSoup(author_response.text, "html.parser")

                
                born_date = author_soup.find(
                    "span", class_="author-born-date"
                ).text
                born_location = author_soup.find(
                    "span", class_="author-born-location"
                ).text
                description = author_soup.find(
                    "div", class_="author-description"
                ).text.strip()

                
                authors_data.append(
                    {
                        "fullname": author_name,
                        "born_date": born_date,
                        "born_location": born_location,
                        "description": description,
                    }
                )

        
        next_button = soup.find("li", class_="next")
        if next_button:
            current_page = next_button.find("a")["href"]
        else:
            current_page = None  

    
    with open(
        "quotes.json", "w", encoding="utf-8"
    ) as f:  
        json.dump(quotes_data, f, ensure_ascii=False, indent=2)


    with open("authors.json", "w", encoding="utf-8") as f:
        json.dump(authors_data, f, ensure_ascii=False, indent=2)

    print("Скрапінг завершено! Файли quotes.json та authors.json створено.")


if __name__ == "__main__":
    scrape_quotes_and_authors()