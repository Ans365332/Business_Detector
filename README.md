# 🚀 Business Detection Automation System

## 📌 Project Overview

This is an automated Python project that detects new businesses (cafes, restaurants, etc.) from Google Maps using SerpAPI.

It processes the data, stores it in MySQL database and Google Sheets, and sends real-time Telegram alerts when a new business is found.

---

## 🎯 Problem It Solves

Manually searching and tracking new businesses is slow and inefficient.

This system automatically:
- Finds businesses from different locations (postcodes)
- Detects new businesses only (avoids duplicates)
- Stores structured data
- Sends instant alerts

---

## ⚙️ Features

- 🔍 Fetch business data using SerpAPI (Google Maps)
- 🧹 Clean and process raw data
- 🆔 Generate unique business ID
- 🆕 Detect new businesses automatically
- 🗄️ Store data in MySQL database
- 📊 Save data in Google Sheets
- 📩 Send Telegram alerts
- 📍 Support multiple postcodes & categories

---

## 🏗️ Project Structure
project/
│
├── scraper/ # Fetch data from API
├── processor/ # Clean data & generate IDs
├── database/ # MySQL operations
├── alerts/ # Telegram bot alerts
├── config/ # Clients (postcode/category list)
│
├── google_sheets.py # Google Sheets integration
├── main.py # Main pipeline


---

## 🔄 How It Works

1. Reads locations & categories from `clients.json`
2. Fetches business data from SerpAPI
3. Cleans and formats the data
4. Generates unique business ID
5. Checks if business already exists
6. If new business:
   - Saves to MySQL database
   - Saves to Google Sheets
   - Sends Telegram alert

---

## ▶️ How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt

# run 
python main.py