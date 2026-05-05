# 📊 Indian Business Data Pipeline (Google Maps Scraping)

## 🚀 Overview

This project is an **end-to-end data scraping and processing pipeline** that extracts real-time business data (restaurants) from **Google Maps** using SerpAPI, processes it using Python, and outputs a **clean, formatted Excel report**.

---

## 🎯 Features

* 🔍 Extracts business data (restaurants) from Google Maps
* 📍 Supports city-based search (e.g., Delhi, Mumbai)
* 🔄 Implements pagination to fetch large datasets (100+ records)
* 🧹 Cleans and validates data using Pandas
* 📊 Outputs **formatted Excel file** (styled headers, auto-width, frozen panes)
* 🌐 Generates **Google Maps links** for each business
* 🚀 Automatically opens selected locations in browser

---

## 🛠️ Tech Stack

* Python
* Pandas
* Requests
* OpenPyXL
* SerpAPI (Google Maps API)

---

## 📁 Project Structure

```
Data Scrapping/
│
├── run.py                 # Entry point
├── requirements.txt       # Dependencies
├── README.md              # Project documentation
│
├── data/                  # Output files
│   └── output.xlsx
│
├── src/
│   ├── scraper.py         # Data extraction logic
│   ├── pipeline.py        # Data cleaning + Excel formatting
│   └── __init__.py
│
└── notebooks/             # (Optional) Analysis notebooks
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone / Download Project

```bash
git clone <your-repo-link>
cd Data-Scrapping
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Add API Key

Open `src/scraper.py` and replace:

```python
API_KEY = "daf312070cbb34fa9ea9ea588dddef791f6a56f30d36397d5fff4cb4fb9b1956"
```

Get API key from: https://serpapi.com/

---

## ▶️ Run the Project

```bash
python run.py
```

---

## 📈 Output

* 📄 `data/output.xlsx`
* Contains:

  * Name
  * Rating
  * Reviews
  * Address
  * Google Maps Link

---

## 💡 Key Highlights

* Built a **scalable scraping system** using pagination
* Added **data validation & cleaning layer**
* Automated **Excel report formatting**
* Integrated **real-world location linking (Google Maps)**

---

## 💼 Use Case

This pipeline can be used for:

* Market research
* Competitor analysis
* Location-based business insights
* Lead generation

---

## 🧠 Learning Outcomes

* API-based data scraping (SerpAPI)
* Data cleaning & transformation (Pandas)
* Excel automation (OpenPyXL)
* Handling real-world data inconsistencies

---

## 🚀 Future Improvements

* Add Power BI dashboard
* Store data in SQL database
* Add multiple categories (cafes, hospitals, etc.)
* Build interactive map visualization

---

## 👨‍💻 Author

Pulkit Srivastava

---

## ⭐ If you like this project

Give it a ⭐ on GitHub!
