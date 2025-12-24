# 🌐 網頁界面部署指南 - 完全圖形化操作

**無需任何命令行操作！只需要瀏覽器！**

---

## 📋 準備工作（5分鐘）

### 您需要：
1. ✅ 一個 GitHub 帳號（免費）- https://github.com/signup
2. ✅ 一個 Render.com 帳號（免費）- https://render.com
3. ✅ 專案文件（已經準備好在您的電腦上）

---

## 🎯 第一步：上傳代碼到 GitHub（網頁操作）

### 1.1 登入 GitHub
- 訪問 https://github.com
- 登入您的帳號（如果沒有，先註冊一個）

### 1.2 創建新倉庫
1. 點擊右上角的 **「+」** → **「New repository」**
2. 填寫信息：
   - **Repository name**: `spikewatch-stock-monitor`
   - **Description**: `美股暴漲股票即時監控平台`
   - **Public** 或 **Private**（選擇 Public）
   - ❌ **不要勾選** "Add a README file"
   - ❌ **不要勾選** "Add .gitignore"
3. 點擊 **「Create repository」**

### 1.3 上傳文件
GitHub 會顯示一個空倉庫頁面，找到 **"uploading an existing file"** 鏈接並點擊

**需要上傳的文件清單：**

📁 **根目錄文件：**
- ✅ `app.py`
- ✅ `utils.py`
- ✅ `requirements.txt`
- ✅ `Procfile`
- ✅ `.python-version`
- ✅ `.gitignore`
- ✅ `README.md`
- ✅ `DEPLOYMENT.md`

📁 **templates 資料夾：**
- 創建 `templates` 資料夾，上傳：
  - ✅ `index.html`

📁 **static 資料夾：**
- 創建 `static/css` 資料夾，上傳：
  - ✅ `style.css`
- 創建 `static/js` 資料夾，上傳：
  - ✅ `script.js`

### 1.4 上傳步驟

**方法 A - 逐個上傳（簡單但較慢）：**
1. 點擊 **"Add file"** → **"Upload files"**
2. 將文件拖拽到頁面
3. 填寫 Commit message：`Add files`
4. 點擊 **"Commit changes"**
5. 重複以上步驟，直到所有文件上傳完畢

**方法 B - 批量上傳（推薦）：**
1. 點擊 **"Add file"** → **"Upload files"**
2. 一次將所有根目錄文件拖拽進去
3. Commit message：`Initial commit - all files`
4. 點擊 **"Commit changes"**
5. 然後分別創建 `templates` 和 `static` 資料夾
   - 點擊 **"Add file"** → **"Create new file"**
   - 在文件名輸入框輸入：`templates/index.html`
   - 將 `index.html` 內容複製貼上
   - Commit
   - 重複此步驟創建其他資料夾和文件

---

## 🚀 第二步：使用 Render.com 部署

### 2.1 註冊/登入 Render
1. 訪問 https://render.com
2. 點擊 **「Get Started for Free」**
3. 選擇 **「GitHub」** 登入（會自動連接您的 GitHub 帳號）
4. 授權 Render 訪問您的 GitHub

### 2.2 創建 Web Service
1. 登入後，點擊 **「New +」** → **「Web Service」**
2. 在列表中找到您剛創建的倉庫：`spikewatch-stock-monitor`
3. 點擊 **「Connect」**

### 2.3 配置服務

在配置頁面填寫：

| 設定項 | 填寫內容 |
|--------|----------|
| **Name** | `spikewatch` (或任何您喜歡的名字) |
| **Region** | Singapore (最接近台灣) |
| **Branch** | `main` |
| **Root Directory** | 留空 |
| **Runtime** | `Python 3` |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `gunicorn app:app` |

**Instance Type 選擇：**
- ✅ 選擇 **「Free」** (每月 750 小時免費)

### 2.4 環境變數（可選，但推薦）

點擊 **「Advanced」** 展開高級設定

添加環境變數（可選）：
- **Key**: `FLASK_ENV`
- **Value**: `production`

### 2.5 添加數據庫（可選但強烈推薦）

1. 在同一個頁面，找到 **「Add Database」** 按鈕
2. 選擇 **「PostgreSQL」**
3. 配置：
   - **Name**: `spikewatch-db`
   - **Database**: 留空自動生成
   - **User**: 留空自動生成
   - **Region**: Singapore
   - **Plan**: **Free** (1GB 存儲空間)
4. 點擊 **「Create Database」**

⚠️ **重要**：數據庫創建後，Render 會自動設置 `DATABASE_URL` 環境變數，我們的代碼已經配置好會自動使用。

### 2.6 開始部署

1. 檢查所有配置無誤後，點擊頁面底部的 **「Create Web Service」**
2. Render 開始自動部署
3. 您會看到實時日誌輸出

### 2.7 等待部署完成

部署過程大約需要 **3-5 分鐘**，您會看到：
```
==> Installing dependencies
==> Building...
==> Your service is live 🎉
```

### 2.8 訪問您的應用

部署成功後，您會獲得一個公開網址：

```
https://spikewatch-XXXX.onrender.com
```

點擊這個網址，您就可以看到您的股票監控平台了！

---

## 🎉 部署完成！

### 您現在可以：

✅ **從任何設備訪問**
- 電腦：直接訪問網址
- 手機：在瀏覽器中打開網址
- 平板：同樣可以訪問

✅ **自動更新代碼**
- 在 GitHub 上修改任何文件
- Render 會自動檢測並重新部署

✅ **監控應用狀態**
- 在 Render Dashboard 查看日誌
- 查看資源使用情況

---

## 📊 測試您的應用

訪問以下網址測試：

1. **主頁**: `https://your-app.onrender.com/`
2. **API 狀態**: `https://your-app.onrender.com/api/status`
3. **數據庫檢查**: `https://your-app.onrender.com/debug/db`

---

## ⚠️ 免費方案限制

### Render.com 免費方案：
- ✅ 750 小時/月（足夠全天候運行）
- ⚠️ 如果 15 分鐘無訪問，服務會**休眠**
- 🔄 首次喚醒需要 1-2 分鐘
- 💾 PostgreSQL 免費 1GB 存儲

### 解決休眠問題：
**方法 1 - 使用 UptimeRobot 保持喚醒**
1. 訪問 https://uptimerobot.com
2. 註冊免費帳號
3. 添加 Monitor：
   - Type: HTTP(s)
   - URL: 您的應用網址
   - Interval: 每 5 分鐘
4. 這樣應用就不會休眠了！

---

## 🆘 常見問題

### Q1: 部署失敗怎麼辦？
**A**: 檢查 Render 的 Logs 頁面，查看錯誤訊息。常見原因：
- `requirements.txt` 有錯誤
- `Procfile` 格式不對
- 文件沒有上傳完整

### Q2: 網站打開很慢？
**A**: 免費方案在休眠後首次訪問會慢。解決方案：
- 使用 UptimeRobot 保持喚醒
- 或升級到付費方案（$7/月）

### Q3: 資料會丟失嗎？
**A**: 
- 使用 PostgreSQL：資料**不會**丟失
- 使用 SQLite：每次重啟會重置（不推薦生產環境）

### Q4: 如何更新代碼？
**A**: 
1. 在 GitHub 網頁界面編輯文件
2. Commit changes
3. Render 自動重新部署（約 2-3 分鐘）

---

## 🎯 下一步

部署成功後，您可以：

1. **分享給朋友**
   - 直接分享網址即可

2. **自訂域名**（可選）
   - 購買域名（如 `mystocks.com`）
   - 在 Render 設定中添加 Custom Domain

3. **添加功能**
   - 修改 `app.py` 添加新功能
   - GitHub 提交後自動部署

---

**有任何問題隨時問我！**
