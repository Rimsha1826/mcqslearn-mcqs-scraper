# MCQsLearn Biology Scraper

This project scrapes **Biology MCQs** from [mcqslearn.com](https://mcqslearn.com/biology/college-biology-quiz-questions-and-answers.php) using **Scrapy**.

## Features
- Extracts chapter links from the Biology MCQs section.
- Collects chapter titles and their corresponding URLs.
- Stores the scraped data into CSV format.

## Files
- `mcqslearn_spider.py` → Scrapy spider code.
- `mcqslearn_biology_mcqs.csv` → Scraped output data.
- `mcqslearn_bio_mcqs.csv` → Additional scraped data.

## How to Run
1. Clone the repository
   ```bash
   git clone https://github.com/YOUR-USERNAME/mcqslearn-mcqs-scraper.git
   cd mcqslearn-mcqs-scraper
pip install scrapy
scrapy runspider mcqslearn_spider.py -o output.csv
