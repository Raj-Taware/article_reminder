import storage
import os

print("Testing Storage...")
if os.path.exists("articles.json"):
    os.remove("articles.json")

# Add Article
print("Adding article...")
success = storage.add_article("https://google.com", "Test Article")
assert success == True
assert os.path.exists("articles.json")

# Add Duplicate
print("Testing duplicate...")
success = storage.add_article("https://google.com", "Duplicate")
assert success == False

# Get Unread
print("Getting unread...")
unread = storage.get_unread_articles()
assert len(unread) == 1
assert unread[0]['url'] == "https://google.com"

# Mark as Sent
print("Marking as sent...")
storage.mark_as_sent([unread[0]['id']])
unread_after = storage.get_unread_articles()
assert len(unread_after) == 0

print("Storage tests passed!")
