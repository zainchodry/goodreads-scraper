
# 📚 Goodreads Best Books Scraper

This project is a **web scraper** built with **Python, Selenium, and BeautifulSoup** to extract data from the Goodreads **Best Books Ever** list.  
It collects **book titles, author names, ratings, and people vote counts** from multiple pages and saves the data in **Excel and CSV formats**.

---

## ✅ Features
- Scrapes book details from **Goodreads Best Books Ever list**.
- Collects:
  - ✅ Title
  - ✅ Author Name
  - ✅ Average Rating
  - ✅ Number of Ratings (People Votes)
- Supports **pagination** (scrapes multiple pages).
- Saves data to:
  - **Excel (`read.xlsx`)**
  - **CSV (`reads.csv`)**
- Uses **Selenium with Headless Chrome** for automation.

---

## 🛠 Requirements
Make sure you have the following installed:
- Python **3.8+**
- Google Chrome **browser**
- ChromeDriver (compatible with your Chrome version)
- Required Python packages:
  ```bash
  pip install selenium beautifulsoup4 pandas
  ```

---

## 📂 Project Structure
```
goodreads-scraper/
│
├── scraper.py       # Main Python script
├── reads.csv        # Output CSV file (after running the script)
├── read.xlsx        # Output Excel file (after running the script)
└── README.md        # Project documentation
```

---

## ▶️ How to Run the Project

1. **Clone the Repository (or download the files)**
   ```bash
   git clone https://github.com/zainchodry/goodreads-scraper.git
   cd goodreads-scraper
   ```

2. **Install dependencies**
   ```bash
   pip install selenium beautifulsoup4 pandas
   ```

3. **Download ChromeDriver**
   - Check your Chrome version and download the matching driver from:  
     [https://chromedriver.chromium.org/downloads](https://chromedriver.chromium.org/downloads)
   - Place the `chromedriver` file in your system PATH.

4. **Run the scraper**
   ```bash
   python scraper.py
   ```

---

## ✅ Output
- `read.xlsx` → Excel file with book data
- `reads.csv` → CSV file with book data

---

## 🖼 Example Output (in console)
```
Title: To Kill a Mockingbird
Author: Harper Lee
Rating: 4.27
People Votes: 5,317,623
**************************************************
```

---

## 📌 Notes
- This scraper is for **educational purposes only**. Do not use it for commercial purposes or violate Goodreads' terms of service.
- Add delays (`time.sleep`) to avoid getting blocked.

---

## 📧 Author
Developed by **Your Name**  
GitHub: [zainchodry](https://github.com/zainchodry)