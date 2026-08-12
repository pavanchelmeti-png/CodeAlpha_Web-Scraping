# CodeAlpha_Web-Scraping
Completed as part of the CodeAlpha Data Analytics Internship. This project uses Python, Requests, BeautifulSoup, and Pandas to scrape book data such as title, price, rating, availability, and URL from Books to Scrape and save it as a structured CSV dataset for further analysis.
# CodeAlpha Web Scraping

## 📌 Project Overview

This project was completed as part of the **CodeAlpha Data Analytics Internship – Task 1: Web Scraping**.

The project uses Python web scraping techniques to collect book information from the **Books to Scrape** website and store the extracted information in a structured CSV dataset.

## 🎯 Objective

The main objective is to collect, organize, and prepare web data for further data analysis.

## 🛠️ Technologies Used

* Python
* Requests
* BeautifulSoup
* Pandas

## 📊 Data Collected

The scraper collects the following information:

* Book Title
* Price
* Rating
* Availability
* Product URL

## 🔄 Project Workflow

```text
Books to Scrape
       ↓
   HTTP Request
       ↓
   BeautifulSoup
       ↓
 Data Extraction
       ↓
 Pandas DataFrame
       ↓
    Data Cleaning
       ↓
      CSV
```

## 📁 Project Files

| File                     | Description                       |
| ------------------------ | --------------------------------- |
| `web_scraping.py`        | Python code used for web scraping |
| `books_data.csv`         | Raw scraped dataset               |
| `cleaned_books.csv`      | Cleaned dataset                   |
| `requirements.txt`       | Required Python libraries         |
| `website_screenshot.png` | Screenshot of the source website  |
| `output_screenshot.png`  | Screenshot of the scraping output |

## 📈 Dataset

Approximately **100 books** were collected from the website.

The raw data is stored in `books_data.csv`, while the cleaned data is stored in `cleaned_books.csv`.

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Install the required libraries

```bash
pip install -r requirements.txt
```

### 3. Run the scraper

```bash
python web_scraping.py
```

The scraped data will be saved as:

```text
books_data.csv
```

## 📷 Screenshots

### Source Website

![Books to Scrape](website_screenshot.png)

### Scraping Output

![Scraping Output](output_screenshot.png)

## 🚀 Future Scope

The cleaned dataset can be used for:

* Exploratory Data Analysis (EDA)
* Data Visualization
* Power BI Dashboard
* Finding trends and patterns
* Generating business insights

## 👨‍💻 Internship

**CodeAlpha Data Analytics Internship**

**Task 1 – Web Scraping**
