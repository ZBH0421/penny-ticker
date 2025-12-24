# SpikeWatch - 雲端部署指南

## 方案一：Render.com（最推薦 - 完全免費）

### 優點：
- ✅ **完全免費**（免費方案包含 750 小時/月）
- ✅ 自動 SSL 證書
- ✅ 支援 SQLite 資料庫
- ✅ GitHub 自動部署
- ✅ 不需要信用卡

### 部署步驟：

1. **上傳到 GitHub**
   ```bash
   # 在專案資料夾中執行
   git init
   git add .
   git commit -m "Initial commit"
   gh repo create fusion-zodiac --public --source=. --remote=origin --push
   ```

2. **註冊 Render.com**
   - 訪問 https://render.com
   - 使用 GitHub 帳號登入

3. **創建 Web Service**
   - 點擊 "New +" → "Web Service"
   - 連接您的 GitHub 倉庫
   - 選擇 `fusion-zodiac` 倉庫
   - 配置如下：
     - **Name**: `spikewatch`
     - **Environment**: `Python 3`
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `gunicorn app:app --bind 0.0.0.0:$PORT`
     - **Plan**: Free

4. **部署完成**
   - Render 會自動構建並部署
   - 您將獲得一個網址：`https://spikewatch.onrender.com`

### 注意事項：
- ⚠️ **免費方案限制**：如果30分鐘無訪問，服務會休眠，下次訪問需等待 1-2 分鐘喚醒
- ⚠️ **資料庫**：SQLite 會在每次休眠後重置，建議升級到 PostgreSQL（Render 提供免費的 PostgreSQL）

---

## 方案二：Railway.app（備選 - 每月 $5 免費額度）

### 優點：
- ✅ 更穩定（不會自動休眠）
- ✅ 支援 PostgreSQL
- ✅ 每月 $5 免費額度

### 部署步驟：
1. 訪問 https://railway.app
2. 使用 GitHub 登入
3. "New Project" → "Deploy from GitHub repo"
4. 選擇您的倉庫
5. Railway 會自動檢測 Flask 應用並部署

---

## 方案三：Vercel + PlanetScale（進階方案）

### 架構：
- **前端**: Vercel（免費）
- **後端 API**: Vercel Serverless Functions
- **資料庫**: PlanetScale MySQL（免費 5GB）

這個方案需要將應用重構為前後端分離架構。

---

## 推薦使用 PostgreSQL（生產環境）

為了避免資料在部署後丟失，建議修改 `app.py` 使用 PostgreSQL：

```python
import os

# 修改資料庫配置
if os.environ.get('DATABASE_URL'):
    # 生產環境 - 使用 PostgreSQL
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL').replace('postgres://', 'postgresql://')
else:
    # 本地開發 - 使用 SQLite
    basedir = os.path.abspath(os.path.dirname(__file__))
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'stocks.db')
```

---

## 環境變數配置

在 Render/Railway 的環境變數設定中添加：

```
DATABASE_URL=postgresql://...  # Render 會自動提供
FLASK_ENV=production
WORKERS=2
```

---

## 測試部署

部署完成後，訪問您的網址：
- **主頁**: `https://your-app.onrender.com/`
- **API 測試**: `https://your-app.onrender.com/api/status`
- **Debug**: `https://your-app.onrender.com/debug/db`

---

## 後續優化建議

1. **添加快取** - 使用 Redis 減少 API 呼叫
2. **定時任務** - 使用 Render Cron Jobs 定期更新股票資料
3. **CDN** - 靜態資源使用 Cloudflare CDN 加速
4. **監控** - 使用 Render 內建的日誌和監控功能

需要我幫您執行部署嗎？
