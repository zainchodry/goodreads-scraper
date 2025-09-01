import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import pandas as pd
import time
import random

options = Options()
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

driver = webdriver.Chrome(options=options)

data = {
    "title": [],
    "author_name": [],
    "rating": [],
    "people_vote": []
}

try:
    for page in range(1, 5):
        url = f"https://www.goodreads.com/list/show/1.Best_Books_Ever?page={page}"
        print(f"Opening page {page}...")

        driver.get(url)
        time.sleep(random.uniform(2, 5))  # Wait for page to load

        soup = BeautifulSoup(driver.page_source, "html.parser")

        titles = soup.select("a.bookTitle")
        author_names = soup.select("a.authorName")
        ratings = soup.select("span.minirating")

        for i in range(len(titles)):
            title = titles[i].get_text(strip=True)
            author_name = author_names[i].get_text(strip=True)
            rating_text = ratings[i].get_text(strip=True)

            # Parse rating and votes
            parts = rating_text.split(" — ")
            rating = parts[0].replace("avg rating", "").strip()
            people_vote = parts[1].replace("ratings", "").strip() if len(parts) > 1 else "N/A"

            data["title"].append(title)
            data["author_name"].append(author_name)
            data["rating"].append(rating)
            data["people_vote"].append(people_vote)

            print(f"Title: {title}")
            print(f"Author: {author_name}")
            print(f"Rating: {rating}")
            print(f"People Votes: {people_vote}")
            print("*" * 50)

    df = pd.DataFrame(data)
    df.to_excel("read.xlsx", index=False)
    df.to_csv("reads.csv", index=False)

except Exception as e:
    print(f"An Exception Occurred: {e}")

finally:
    driver.quit()
    print("Data Scraped Successfully")
