import storage
import os

print("Testing Mark as Read Logic...")
if os.path.exists("articles.json"):
    os.remove("articles.json")

# 1. Add Article
url = "https://example.com/persistent"
storage.add_article(url, "Persistent Article")

# 2. Get Unread (Should be 1)
unread = storage.get_unread_articles()
assert len(unread) == 1
val_id = unread[0]['id']

# 3. Mark as Sent (Simulate Weekly Email)
print("Marking as sent...")
storage.mark_as_sent([val_id])

# 4. Get Unread AGAIN (Should STILL be 1 per new logic)
unread_again = storage.get_unread_articles()
if len(unread_again) == 1:
    print("SUCCESS: Article persisted after sending.")
else:
    print("FAILURE: Article disappeared after sending.")
    exit(1)

# 5. Mark as Read (Explicit User Action)
print("Marking as read...")
count = storage.mark_as_read(url)
assert count == 1

# 6. Get Unread (Should be 0)
final_unread = storage.get_unread_articles()
if len(final_unread) == 0:
    print("SUCCESS: Article removed after marking mark read.")
else:
    print("FAILURE: Article still presently.")
    exit(1)

print("Mark as Read logic verified!")
