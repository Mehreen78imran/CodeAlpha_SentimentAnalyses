# Customer Review Sentiment Analyzer

A beginner-friendly Python sentiment analysis project that analyzes customer reviews, classifies them into Positive, Negative, or Neutral categories, and generates a summary report with sentiment distribution charts.

---

## Project Overview
This project is designed as a **Data Analyst / Python portfolio project**.  
It uses **VADER Sentiment Analysis** to process customer reviews and determine whether a review expresses a positive, negative, or neutral opinion.

The project automatically:
- creates a sample reviews dataset if `reviews.csv` is missing
- cleans and preprocesses review data
- calculates a sentiment score for each review
- classifies each review as Positive, Negative, or Neutral
- saves analyzed results to CSV
- generates a sentiment summary report
- creates a sentiment distribution chart

---

## Features
- Loads review data from CSV
- Automatically creates a sample dataset if the file is missing
- Removes empty and duplicate reviews
- Performs sentiment analysis using **VADER**
- Generates:
  - sentiment score
  - sentiment label
- Exports:
  - analyzed reviews CSV
  - text-based summary report
  - sentiment distribution chart

---

## Technologies Used
- **Python**
- **Pandas**
- **Matplotlib**
- **VADER Sentiment Analyzer**

---

## Project Structure
```bash
customer-review-sentiment-analyzer/
│── sentiment_analysis_project.py
│── reviews.csv
│── analyzed_reviews.csv
│── sentiment_summary.txt
│── charts/
│   └── sentiment_distribution.png
│── requirements.txt
│── README.md
│── .gitignore
