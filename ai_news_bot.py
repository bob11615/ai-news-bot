import os
import requests
from datetime import datetime

# ========== CONFIGURATION ==========
TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
CHAT_ID = "7690218129"
NEWS_API_KEY = os.environ.get("NEWS_API_KEY")
# ====================================

def get_ai_news():
    """Fetch latest AI news from NewsAPI"""
    url = "https://newsapi.org/v2/everything"
    params = {
        "q": "artificial intelligence OR AI OR machine learning OR ChatGPT OR OpenAI OR Gemini OR Claude",
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": 5,
        "apiKey": NEWS_API_KEY
    }
    response = requests.get(url, params=params)
    data = response.json()
    return data.get("articles", [])

def format_message(articles):
    """Format news articles into a nice Telegram message"""
    today = datetime.now().strftime("%d %B %Y")
    message = f"🤖 *AI NEWS UPDATE*\n📅 {today}\n\n"
    
    for i, article in enumerate(articles, 1):
        title = article.get("title", "No title")
        url = article.get("url", "")
        source = article.get("source", {}).get("name", "Unknown")
        
        message += f"*{i}. {title}*\n"
        message += f"📰 {source}\n"
        message += f"🔗 [Read more]({url})\n\n"
    
    message += "━━━━━━━━━━━━━━━\n"
    message += "🔄 _Auto-updated daily_"
    return message

def send_telegram(message):
    """Send message to Telegram"""
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "Markdown",
        "disable_web_page_preview": False
    }
    response = requests.post(url, json=payload)
    return response.json()

def main():
    print("Fetching AI news...")
    articles = get_ai_news()
    
    if not articles:
        print("No articles found!")
        return
    
    message = format_message(articles)
    result = send_telegram(message)
    
    if result.get("ok"):
        print("✅ News sent successfully to Telegram!")
    else:
        print(f"❌ Error: {result}")

if __name__ == "__main__":
    main()
