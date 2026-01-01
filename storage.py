import json
import os
import uuid
from datetime import datetime

STORAGE_FILE = 'articles.json'

def load_articles():
    if not os.path.exists(STORAGE_FILE):
        return []
    try:
        with open(STORAGE_FILE, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def save_articles(articles):
    with open(STORAGE_FILE, 'w') as f:
        json.dump(articles, f, indent=4)

def add_article(url, description=""):
    articles = load_articles()
    # Check for duplicates
    if any(a['url'] == url for a in articles):
        return False
    
    new_article = {
        "id": str(uuid.uuid4()),
        "url": url,
        "description": description,
        "status": "unread",
        "added_at": datetime.now().isoformat()
    }
    articles.append(new_article)
    save_articles(articles)
    return True

def get_unread_articles():
    articles = load_articles()
    # Now we return anything that is NOT 'read'.
    # This means 'unread' and 'sent' are both returned, creating a persistent reminder.
    return [a for a in articles if a['status'] != 'read']

def mark_as_sent(article_ids):
    articles = load_articles()
    for article in articles:
        if article['id'] in article_ids:
            article['status'] = 'sent' 
    save_articles(articles)

def mark_as_read(url):
    articles = load_articles()
    count = 0
    for article in articles:
        # Check for exact match or maybe just if the URL is in the stored URL
        if article['url'] == url and article['status'] != 'read':
            article['status'] = 'read'
            count += 1
    save_articles(articles)
    return count
