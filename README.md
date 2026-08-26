# 🏦 Bloomberg Luxury Stock Terminal

A modern, interactive, and professional **Stock Market Analysis Dashboard** built with Python and Streamlit.

The Bloomberg Luxury Stock Terminal provides a centralized interface for analyzing stock market data through interactive charts, technical indicators, fundamental analysis, portfolio tracking, stock comparison, and market news.

---

## 📌 Project Overview

The **Bloomberg Luxury Stock Terminal** is designed as a professional financial analytics dashboard inspired by modern stock market terminals.

The application allows users to enter a stock ticker and explore historical market data through multiple analytical modules.

It combines:

- 📊 Market Data Analysis
- 📈 Technical Indicators
- 💰 Fundamental Analysis
- 🔄 Stock Comparison
- 💼 Portfolio Tracking
- 📰 Market News
- 📉 Interactive Financial Charts

The application provides an intuitive and visually rich interface for exploring stock market information.

---

# ✨ Key Features

## 🏠 Market Overview

The Market Overview dashboard provides a complete snapshot of a selected stock.

### Features

- Stock ticker search
- Historical price data
- Interactive candlestick chart
- EMA 20
- EMA 50
- Trading volume
- RSI indicator
- Highest price
- Lowest price
- Current price
- Volatility analysis
- Buy / Sell / Hold signal

---

## 📊 Technical Analysis

The Technical Analysis module provides detailed analysis of price trends using technical indicators.

### Indicators

- EMA 20
- EMA 50
- EMA 200
- RSI
- Closing price trend
- Overbought detection
- Oversold detection
- Neutral RSI detection

### RSI Interpretation

| RSI Value | Market Condition |
|-----------|------------------|
| Above 70 | 🔴 Overbought |
| 30 – 70 | 🟡 Neutral |
| Below 30 | 🟢 Oversold |

---

## 💰 Fundamental Analysis

The Fundamental Analysis module helps users understand the financial health and valuation of a company.

It provides important company-level information and financial metrics for investment research.

---

## 🔄 Stock Comparison

The Stock Comparison module allows users to compare multiple stocks and analyze their market performance.

Users can compare stocks based on their historical market data and visualize differences through interactive charts.

---

## 💼 Portfolio

The Portfolio module provides a centralized view for monitoring selected stocks.

It helps users organize and analyze their stock holdings within the dashboard.

---

## 📰 Market News

The Market News module provides relevant financial news related to selected stocks.

This helps users combine quantitative market analysis with current market information.

---

# 📈 Interactive Charts

The application uses **Plotly** to provide interactive financial visualizations.

### Supported visualizations

- Candlestick charts
- EMA trend lines
- RSI charts
- Volume charts
- Historical price charts
- Comparison charts

Users can zoom, pan, hover over data points, and interact with charts dynamically.

---

# 🧠 Technologies Used

### Programming Language

- Python

### Framework

- Streamlit

### Data Analysis

- Pandas
- NumPy

### Financial Data

- yFinance

### Visualization

- Plotly

### Development Tools

- Visual Studio Code
- Git
- GitHub

---

# 📁 Project Structure

```text
Bloomberg-Luxury-Stock-Terminal/
│
├── app.py
├── requirements.txt
├── README.md
│
├── pages/
│   ├── 1_Overview.py
│   ├── 2_Technical.py
│   ├── 3_Fundamentals.py
│   ├── 4_Compare.py
│   ├── 5_Portfolio.py
│   └── 6_News.py
│
└── src/
    ├── __init__.py
    ├── analysis.py
    ├── data_fetcher.py
    ├── forecast.py
    ├── fundamentals.py
    ├── news.py
    └── signals.py


⚙️ Installation
1. Clone the Repository
git clone https://github.com/nidhibahurupi03-hue/Bloomberg-Luxury-Stock-Terminal.git

2. Navigate to the Project
cd Bloomberg-Luxury-Stock-Terminal

3. Create a Virtual Environment
python -m venv venv

Windows
venv\Scripts\activate

macOS / Linux
source venv/bin/activate


📦 Install Dependencies

Install all required Python packages using:
pip install -r requirements.txt
▶️ Run the Application

Start the Streamlit application using:
streamlit run app.py
The application will open automatically in your browser.

🖥️ Application Workflow

User
  │
  ▼
Enter Stock Ticker
  │
  ▼
Fetch Market Data
  │
  ▼
Data Processing
  │
  ├── Price Analysis
  ├── Technical Indicators
  ├── Fundamental Analysis
  ├── Stock Comparison
  ├── Portfolio Analysis
  └── Market News
  │
  ▼
Interactive Dashboard

📊 Technical Analysis Workflow

Stock Market Data
        │
        ▼
Data Cleaning
        │
        ▼
Price & Volume Data
        │
        ├── EMA 20
        ├── EMA 50
        ├── EMA 200
        └── RSI
        │
        ▼
Trend Analysis
        │
        ▼
Trading Signal

🔐 Data Source

Market data is retrieved using the Yahoo Finance data interface through yFinance.
The application uses historical market information to generate analytical charts and indicators.
Note: This project is intended for educational and analytical purposes and should not be considered financial advice.

🚀 Future Enhancements

Planned improvements may include:
🤖 Machine Learning based stock prediction
📈 Advanced forecasting models
🔔 Price alerts
📊 More technical indicators
🧠 AI-powered market insights
📱 Responsive mobile interface
☁️ Cloud deployment
🔐 User authentication
💾 Persistent portfolio storage
📉 Advanced risk analysis


📸 Screenshots
🏠 Home Dashboard
📊 Market Overview
📈 Technical Analysis
💰 Fundamental Analysis
🔄 Stock Comparison
💼 Portfolio
📰 Market News


👩‍💻 Author
Nidhi Bahurupi
Computer Engineering Student

GitHub
https://github.com/nidhibahurupi03-hue

⭐ Project
If you find this project useful or interesting, consider giving the repository a ⭐ on GitHub.

📄 License
This project is developed for educational and demonstration purposes.
