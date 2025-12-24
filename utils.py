import pandas as pd
import requests
import io

# Headers to prevent 403 Forbidden errors from Wikipedia/GitHub
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

def get_sp500_tickers():
    try:
        url = 'https://en.wikipedia.org/wiki/List_of_S%26P_500_companies'
        # pandas read_html can accept storage_options or we can fetch with requests first
        r = requests.get(url, headers=HEADERS)
        tables = pd.read_html(io.StringIO(r.text))
        df = tables[0]
        # Some tickers on wiki use '.' instead of '-' which yahoo prefers
        tickers = df['Symbol'].tolist()
        tickers = [t.replace('.', '-') for t in tickers]
        return tickers
    except Exception as e:
        print(f"Error fetching S&P 500: {e}")
        return []

def get_russell2000_tickers():
    try:
        # Using a raw csv from github as a fallback/source
        url = 'https://raw.githubusercontent.com/ikoniaris/Russell2000/master/russell_2000_components.csv'
        s = requests.get(url, headers=HEADERS).content
        df = pd.read_csv(io.StringIO(s.decode('utf-8')))
        # Assuming the column is 'Ticker' based on typical csvs
        if 'Ticker' in df.columns:
            return df['Ticker'].tolist()
        return df.iloc[:, 0].tolist() 
    except Exception as e:
        print(f"Error fetching Russell 2000: {e}")
        return []

def get_all_tickers():
    import os
    csv_file = 'tickers_cache.csv'
    
    # Check if cache exists
    if os.path.exists(csv_file):
        try:
            print("Loading tickers from cache...")
            df = pd.read_csv(csv_file)
            return df['Symbol'].tolist()
        except Exception as e:
            print(f"Error reading cache: {e}")

    sp500 = get_sp500_tickers()
    rGb = get_russell2000_tickers()
    
    # Combine and dedupe
    combined = list(set(sp500 + rGb))
    print(f"Loaded {len(sp500)} S&P500 and {len(rGb)} Russell 2000 tickers. Total unique: {len(combined)}")
    
    # Save to CSV
    try:
        pd.DataFrame(combined, columns=['Symbol']).to_csv(csv_file, index=False)
        print("Saved tickers to cache.")
    except Exception as e:
        print(f"Error saving cache: {e}")
        
    return combined
