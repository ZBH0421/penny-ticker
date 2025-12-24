# 🚀 SpikeWatch - Premium Stock Monitor

> **Real-time tracking of surging US stocks with a professional-grade monitoring platform.**
> Combining extreme aesthetics with precise data analysis to empower your investment decisions.

[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![Flask Framework](https://img.shields.io/badge/framework-Flask-lightgrey.svg)](https://flask.palletsprojects.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## ✨ Core Highlights

*   **📈 Global Market Monitoring**: Real-time tracking of thousands of US stocks to capture market pulse accurately.
*   **🔥 Surging Radar System**: Proprietary algorithms to filter the strongest performers over Daily, Weekly, Monthly, and even Bi-monthly periods.
*   **📊 Immersive Interactive Charts**: Supports 1D, 5D, 1M, 6M, and YTD timeframes with seamless transitions.
*   **🎨 Premium Visual Aesthetics**: Built with **Glassmorphism** design language, featuring elegant purple gradients and smooth animations.
*   **🏢 Smart Market Cap Filtering**: Easily switch between Small-cap, Mid-cap, and Mega-cap (Mega Cap) stocks.
*   **⚡ Real-time Data Sync**: Integrated with Finviz for trending tickers and yFinance for precise historical reports.

---

## 📸 Interface Overview

| 📊 Real-time Ranking | 📈 Trend Analysis |
| :---: | :---: |
| ![Screen1](https://via.placeholder.com/400x250?text=Premium+Glassmorphism+Dashboard) | ![Screen2](https://via.placeholder.com/400x250?text=Interactive+Stock+Charts) |

---

## 🛠 Technical Architecture

This system utilizes a modern technology stack to ensure high performance and scalability:

-   **Backend**: `Flask` architecture with `SQLAlchemy` ORM for database management.
-   **Data Sync**: Leveraging `yFinance` for accurate historical data and `Finviz` for real-time stock indicators.
-   **Frontend**: Built with `Vanilla JS` (ES6+) for blazing-fast load speeds, using `Chart.js` for complex data visualization.
-   **UI/UX**: Custom `CSS Modern Variables` design system, fully optimized for Dark Mode.
-   **Cloud Native**: Fully compatible with `Render`, `Railway`, `Heroku`, and other cloud platforms.

---

## 📦 Local Quick Start

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/your-username/stock-monitor.git
    cd stock-monitor
    ```

2.  **Create Virtual Environment**
    ```bash
    python -m venv .venv
    # Windows:
    .venv\Scripts\activate
    # macOS/Linux:
    source .venv/bin/activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Launch the Engine**
    ```bash
    python app.py
    ```
    Access at: `http://127.0.0.1:5000`

---

## 🌐 Deployment Guide

We recommend using **Render** for zero-cost deployment:

1.  Create a new Repository on GitHub and upload the code.
2.  Click `New Web Service` on the Render dashboard.
3.  Connect to this project's repository.
4.  Set Start Command: `gunicorn app:app` (ensure `gunicorn` is in `requirements.txt`).
5.  **Environment Variables**:
    - `FLASK_ENV`: `production`
    - `DATABASE_URL`: Required for cloud databases; defaults to SQLite if empty.

---

## 🔧 API Documentation

Standardized API endpoints for extended usage:

-   `GET /api/status`: Check background scanner heartbeat and data health.
-   `GET /api/top-stocks`: Supports `period` (1d/1w/1m) and `category` (all/small/mega) parameters.
-   `GET /api/history/<symbol>`: Fetch historical K-line data for a specific ticker.
-   `GET /debug/db`: Quick diagnosis of local database storage.

---

## 🚀 Future Roadmap

*   [ ] **AI Trend Prediction**: Implementing machine learning to forecast short-term price fluctuations.
*   [ ] **Smart Alerts**: Integrating Telegram/Discord Bots for real-time push notifications of price surges.
*   [ ] **User Personalization**: Watchlist features and customizable scanner parameters.

---

## 📄 License

This project is licensed under the **MIT License**. Feel free to fork and build upon it.

---

## 👨‍💻 Connect With Us

If you have suggestions or find bugs, feel free to submit a **Pull Request** or open an **Issue**.

*   **Maintainer**: `Your Name`
*   **Developed in**: 2025

---
_Give this project a ⭐ Star if you find it helpful!_
