import requests
from datetime import datetime, timedelta

def fetch_repos(days):
    date = (datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d')
    
    url = f"https://api.github.com/search/repositories?q=created:>{date}&sort=stars"
    
    response = requests.get(url)
    
    if response.status_code != 200:
        print("Error fetching data")
        return {}
    
    return response.json()