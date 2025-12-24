from flask import Flask, render_template, jsonify, request
import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
import time
import random
import threading
from utils import get_all_tickers
from flask_sqlalchemy import SQLAlchemy
import os
from finvizfinance.screener.overview import Overview


app = Flask(__name__)

# Database Config - Auto-detect environment
database_url = os.environ.get('DATABASE_URL')
if database_url:
    # Cloud environment (Render/Railway) - Use PostgreSQL
    # Fix for SQLAlchemy 1.4+ which doesn't accept postgres://
    if database_url.startswith('postgres://'):
        database_url = database_url.replace('postgres://', 'postgresql://', 1)
    app.config['SQLALCHEMY_DATABASE_URI'] = database_url
    print(f"[PROD] Using PostgreSQL database")
else:
    # Local development - Use SQLite
    basedir = os.path.abspath(os.path.dirname(__file__))
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'stocks.db')
    print(f"[DEV] Using SQLite database")

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Database Model
class Stock(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    symbol = db.Column(db.String(10), unique=True, nullable=False)
    name = db.Column(db.String(100))
    price = db.Column(db.Float)
    market_cap = db.Column(db.Float)
    change_1d = db.Column(db.Float)
    change_1w = db.Column(db.Float)
    change_1m = db.Column(db.Float)
    change_2m = db.Column(db.Float)
    last_updated = db.Column(db.DateTime, default=datetime.utcnow)

# Initialize DB
with app.app_context():
    db.create_all()
    print("Database initialized successfully")


SCAN_STATUS = {
    'total': 0,
    'scanned': 0,
    'is_scanning': False
}

# Load tickers on startup
print("Loading Tickers...")
MASTER_TICKER_LIST = get_all_tickers()
if not MASTER_TICKER_LIST:
    MASTER_TICKER_LIST = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'TSLA'] # Fallback
SCAN_STATUS['total'] = len(MASTER_TICKER_LIST)


def get_finviz_hot_stocks():
    """Fetch top gainers from Finviz to prioritize scanning."""
    try:
        print("Fetching hot stocks from Finviz...")
        foverview = Overview()
        foverview.set_filter(signal='Top Gainers')
        df = foverview.screener_view()
        # Return listing of symbols
        if 'Ticker' in df.columns:
            return df['Ticker'].tolist()
        return []
    except Exception as e:
        print(f"Finviz Error: {e}")
        return []

def get_stock_change(ticker_symbol):
    try:
        ticker = yf.Ticker(ticker_symbol)
        hist = ticker.history(period="3mo")
        
        if len(hist) < 5:
            return None
            
        info = ticker.info
        market_cap = info.get('marketCap', 0)
        current_price = hist['Close'].iloc[-1]
        
        def get_pct(days):
            if len(hist) > days:
                past_price = hist['Close'].iloc[-days-1]
                return ((current_price - past_price) / past_price) * 100
            return 0.0

        return {
            'symbol': ticker_symbol,
            'price': round(current_price, 2),
            'name': info.get('shortName', ticker_symbol),
            'market_cap': market_cap,
            'change_1d': get_pct(1),
            'change_1w': get_pct(5),
            'change_1m': get_pct(21),
            'change_2m': get_pct(42)
        }
    except Exception as e:
        return None

def get_stock_history_data(symbol, period='1mo'):
    """Fetch historical data for charting - SIMPLIFIED VERSION."""
    try:
        print(f"[API] Fetching history for {symbol} period={period}")
        ticker = yf.Ticker(symbol)
        
        # Map our UI periods to yfinance periods
        period_map = {
            '1d': '2d',
            '5d': '5d',
            '1w': '5d',
            '1mo': '1mo',
            '1m': '1mo',
            '2m': '3mo',
            '3mo': '3mo',
            '6mo': '6mo',
            'ytd': 'ytd',
            'max': 'max'
        }
        
        yf_period = period_map.get(period, '1mo')
        
        # Use simple daily interval for all periods - no complex interval logic
        hist = ticker.history(period=yf_period, interval='1d')
        
        if hist.empty:
            print(f"[WARNING] No history data for {symbol}")
            return []
        
        print(f"[SUCCESS] Got {len(hist)} rows for {symbol}")
        
        data = []
        for date, row in hist.iterrows():
            data.append({
                'date': date.strftime('%Y-%m-%d'),
                'price': float(row['Close'])
            })
        
        return data
        
    except Exception as e:
        print(f"[ERROR] History fetch failed for {symbol}: {e}")
        import traceback
        traceback.print_exc()
        return []

def background_scanner():
    global SCAN_STATUS
    
    # Priority list of known Mega Caps/Popular stocks to ensure they appear first
    PRIORITY_LIST = [
        'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'TSLA', 'META', 'AMD', 'NFLX', 
        'INTC', 'PYPL', 'ADBE', 'CSCO', 'PEP', 'AVGO', 'QCOM', 'TXN', 'COST', 
        'TMUS', 'SBUX', 'AMGN', 'GILD', 'MDLZ', 'BKNG', 'ADP', 'ISRG', 'REGN',
        'VRTX', 'LRCX', 'MU', 'CSX', 'PANW', 'SNPS', 'KLAC', 'CDNS', 
        'MELI', 'MAR', 'ORLY', 'MRNA', 'CTAS', 'FTNT', 'WDAY', 'NXPI', 'KDP', 
        'DXCM', 'EXC', 'AEP', 'ADSK', 'IDXX', 'BIIB', 'PAYX', 'PCAR', 'ROST', 
        'LULU', 'MNST', 'ILMN', 'ODFL', 'CHTR', 'FAST', 'EA', 'CTSH', 'VRSK', 
        'CPRT', 'SIRI', 'DLTR', 'TEAM', 'XEL', 'FANG', 'ANSS', 'EBAY', 'ALGN', 
        'ZM', 'ZS', 'CRWD', 'DDOG', 'NET', 'PLTR', 'GME', 'AMC', 'COIN', 'HOOD',
        'BRK-B', 'LLY', 'UNH', 'JNJ', 'XOM', 'JPM', 'PG', 'MA', 'HD', 'CVX', 
        'MRK', 'ABBV', 'KO', 'BAC', 'MCD', 'CRM', 'PFE', 'TMO'
    ]
    
    # Create a separate app context for the thread
    with app.app_context():
        # Phase 0: Finviz Fast Discovery (New Feature)
        hot_stocks = get_finviz_hot_stocks()
        if hot_stocks:
            print(f"Found {len(hot_stocks)} hot stocks via Finviz! Prioritizing them.")
            PRIORITY_LIST = list(set(hot_stocks + PRIORITY_LIST))

        # Phase 1: Priority Scan
        print("Starting Priority Scan (Mega Caps & Hot Stocks Scan)...")
        for ticker in PRIORITY_LIST:
             # Force update for priority list, do not skip
            existing = Stock.query.filter_by(symbol=ticker).first()
                
            data = get_stock_change(ticker)
            if data:
                print(f"Priority Update: {ticker} - ${data['price']}")
                if existing:
                    existing.price = data['price']
                    existing.market_cap = data['market_cap']
                    existing.change_1d = data['change_1d']
                    existing.change_1w = data['change_1w']
                    existing.change_1m = data['change_1m']
                    existing.change_2m = data['change_2m']
                    existing.last_updated = datetime.utcnow()
                else:
                    new_stock = Stock(
                        symbol=data['symbol'],
                        name=data['name'],
                        price=data['price'],
                        market_cap=data['market_cap'],
                        change_1d=data['change_1d'],
                        change_1w=data['change_1w'],
                        change_1m=data['change_1m'],
                        change_2m=data['change_2m']
                    )
                    db.session.add(new_stock)
                
                try:
                    db.session.commit()
                except Exception as e:
                    print(f"DB Error: {e}")
                    db.session.rollback()
            
            SCAN_STATUS['scanned'] += 1
            time.sleep(0.1) # Go faster

        # Phase 2: Infinite Random Scan
        while True:
            SCAN_STATUS['is_scanning'] = True
            
            scan_list = list(MASTER_TICKER_LIST)
            random.shuffle(scan_list)
            
            batch_size = 10
            for i in range(0, len(scan_list), batch_size):
                batch = scan_list[i : i+batch_size]
                
                for ticker in batch:
                    # Check if recently updated (skip if updated < 1 hour ago)
                    existing = Stock.query.filter_by(symbol=ticker).first()
                    if existing and existing.last_updated > datetime.utcnow() - timedelta(minutes=60):
                        continue # Skip fresh data
                        
                    data = get_stock_change(ticker)
                    if data:
                        if existing:
                            existing.price = data['price']
                            existing.market_cap = data['market_cap']
                            existing.change_1d = data['change_1d']
                            existing.change_1w = data['change_1w']
                            existing.change_1m = data['change_1m']
                            existing.change_2m = data['change_2m']
                            existing.last_updated = datetime.utcnow()
                        else:
                            new_stock = Stock(
                                symbol=data['symbol'],
                                name=data['name'],
                                price=data['price'],
                                market_cap=data['market_cap'],
                                change_1d=data['change_1d'],
                                change_1w=data['change_1w'],
                                change_1m=data['change_1m'],
                                change_2m=data['change_2m']
                            )
                            db.session.add(new_stock)
                        
                        try:
                            db.session.commit()
                        except:
                            db.session.rollback()
                    
                    SCAN_STATUS['scanned'] += 1
                    
                time.sleep(1) # Polite delay
                
            SCAN_STATUS['is_scanning'] = False
            print("Full Scan Completed. Sleeping.")
            time.sleep(60*5)

# Start Thread
scanner_thread = threading.Thread(target=background_scanner, daemon=True)
scanner_thread.start()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/status')
def get_status():
    # Use database query for accurate count
    count = Stock.query.count()
    return jsonify({
        'total': SCAN_STATUS['total'],
        'scanned': SCAN_STATUS['scanned'],
        'count': count,
        'is_scanning': SCAN_STATUS['is_scanning']
    })

@app.route('/api/top-stocks')
def get_top_stocks():
    period = request.args.get('period', '1w')
    cap_category = request.args.get('category', 'all')
    
    query = Stock.query
    
    # Cap Filter
    if cap_category == 'small':
        query = query.filter(Stock.market_cap < 1_000_000_000)
    elif cap_category == 'mid':
        query = query.filter(Stock.market_cap >= 1_000_000_000, Stock.market_cap < 100_000_000_000)
    elif cap_category == 'mega':
        query = query.filter(Stock.market_cap >= 100_000_000_000)
        
    # Sort
    if period == '1m':
        query = query.order_by(Stock.change_1m.desc())
    elif period == '2m':
        query = query.order_by(Stock.change_2m.desc())
    elif period == '1d':
        query = query.order_by(Stock.change_1d.desc())
    else:
        query = query.order_by(Stock.change_1w.desc())
        
    top_stocks = query.limit(20).all()
    
    results = []
    for s in top_stocks:
        if period == '1m': pct = s.change_1m
        elif period == '2m': pct = s.change_2m
        elif period == '1d': pct = s.change_1d
        else: pct = s.change_1w
            
        results.append({
            'symbol': s.symbol,
            'name': s.name,
            'price': s.price,
            'change_percent': pct,
            'market_cap': s.market_cap
        })
        
    return jsonify(results)

@app.route('/api/history/<symbol>')
def get_history(symbol):
    period = request.args.get('period', '1w')
    history = get_stock_history_data(symbol, period)
    return jsonify(history)

@app.route('/debug/db')
def debug_db():
    """Database inspection page"""
    stocks = Stock.query.limit(100).all()
    
    html = "<html><head><title>DB Debug</title></head><body>"
    html += "<h1>Database Debug</h1>"
    html += f"<h2>Stocks ({len(stocks)})</h2>"
    html += "<table border='1'><tr><th>Symbol</th><th>Price</th><th>1D%</th><th>1W%</th><th>Updated</th></tr>"
    
    for s in stocks:
        html += f"<tr><td>{s.symbol}</td><td>${s.price}</td><td>{s.change_1d:.2f}%</td><td>{s.change_1w:.2f}%</td><td>{s.last_updated}</td></tr>"
    
    html += "</table></body></html>"
    
    return html

if __name__ == '__main__':
    app.run(debug=True, port=5000, use_reloader=False)
