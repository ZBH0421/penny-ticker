# 🚀 SpikeWatch - Premium Stock Monitor

> **即時追蹤美股市場暴漲股票的專業級監控平台**
> 結合了極致的視覺美學與精確的數據分析，為您的投資決策提供強大助力。

[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![Flask Framework](https://img.shields.io/badge/framework-Flask-lightgrey.svg)](https://flask.palletsprojects.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## ✨ 核心亮點

*   **📈 全球視野監控**：即時追蹤數千支美股實時價格變動，精確捕捉市場脈動。
*   **🔥 暴漲雷達系統**：獨家算法自動篩選單日、單週、單月、甚至雙月漲幅最強勁的標的。
*   **📊 沉浸式互動圖表**：支援 1D, 5D, 1M, 6M, YTD 多重時間軸切換，趨勢一目了然。
*   **🎨 極致視覺美學**：採用 **Glassmorphism (玻璃擬態)** 設計語言，搭配質感紫色調與動態平滑動畫。
*   **🏢 智慧市值分類**：自定義過濾器，輕鬆在小型股、中型股與巨型股(Mega Cap)之間切換。
*   **⚡ 數據實時同步**：整合 Finviz 熱門標的抓取與 yFinance 精準報表。

---

## 📸 介面概覽

| 📊 即時排行 | 📈 趨勢分析 |
| :---: | :---: |
| ![Screen1](https://via.placeholder.com/400x250?text=Premium+Glassmorphism+Dashboard) | ![Screen2](https://via.placeholder.com/400x250?text=Interactive+Stock+Charts) |

---

## 🛠 技術架構

本系統採用現代化技術棧，確保高效能與高擴展性：

-   **Backend**: `Flask` 架構搭配 `SQLAlchemy` ORM 管理。
-   **Data Sync**: 使用 `yFinance` 獲取精確歷史數據，並串接 `Finviz` 實時選股指標。
-   **Frontend**: 核心採用 `Vanilla JS` (ES6+) 以獲得極致加載速度，並使用 `Chart.js` 處理複雜圖表。
-   **UI/UX**: 自定義 `CSS Modern Variable` 設計系統，完美適配 Dark Mode。
-   **Cloud Native**: 完美兼容 `Render`, `Railway`, `Heroku` 等雲端平台。

---

## 📦 本地快速啟動

1.  **克隆專案**
    ```bash
    git clone https://github.com/你的用戶名/stock-monitor.git
    cd stock-monitor
    ```

2.  **建立虛擬環境**
    ```bash
    python -m venv .venv
    # Windows:
    .venv\Scripts\activate
    # macOS/Linux:
    source .venv/bin/activate
    ```

3.  **安裝依賴**
    ```bash
    pip install -r requirements.txt
    ```

4.  **啟動引擎**
    ```bash
    python app.py
    ```
    訪問：`http://127.0.0.1:5000`

---

## 🌐 部署指南

我們推薦使用 **Render** 進行零成本部署：

1.  GitHub 新建 Repository 並上傳代碼。
2.  在 Render 儀表板點選 `New Web Service`。
3.  連接本專案倉庫。
4.  設定 Start Command: `gunicorn app:app` (需在 requirements.txt 加入 gunicorn)。
5.  **環境變數**:
    - `FLASK_ENV`: `production`
    - `DATABASE_URL`: 若使用雲端資料庫請填入，否則預設使用 SQLite。

---

## 🔧 API 說明文件

系統提供標準化 API 介面供擴展使用：

-   `GET /api/status` : 檢查後台掃描器心跳與數據健康度。
-   `GET /api/top-stocks` : 支持 `period` (1d/1w/1m) 與 `category` (all/small/mega) 參數。
-   `GET /api/history/<symbol>` : 獲取指定標的的歷史 K 線數據。
-   `GET /debug/db` : 快速診斷當前本地庫存數據量。

---

## 🚀 未來藍圖

*   [ ] **AI 趨勢預測**: 引入機器學習預測短期價格波動。
*   [ ] **智能警報系統**: 整合 Telegram/Discord Bot 實時推播突發暴漲。
*   [ ] **用戶個人化**: 收藏夾功能與自定義掃描器參數。

---

## 📄 開源協議

本專案遵循 **MIT License**。歡迎 Fork 與自由發揮。

---

## 👨‍💻 加入我們

如果您有任何建議或發現 Bug，歡迎提交 **Pull Request** 或發起 **Issue**。

*   **專案維護者**: `Your Name`
*   **開發日期**: 2025

---
_給予本專案一個 ⭐ Star，是我們持續更新的最大動力！_
