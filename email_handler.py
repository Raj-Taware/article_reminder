import imaplib
import smtplib
import email
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.header import decode_header
import os
import re
from dotenv import load_dotenv
import storage

load_dotenv()

IMAP_SERVER = "imap.gmail.com"
SMTP_SERVER = "smtp.gmail.com"
EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

class EmailHandler:
    def __init__(self):
        if not EMAIL_ADDRESS or not EMAIL_PASSWORD:
            raise ValueError("Email credentials not set in .env")

    def check_for_new_articles(self):
        print("Checking for new articles...")
        try:
            # Connect to IMAP
            mail = imaplib.IMAP4_SSL(IMAP_SERVER)
            mail.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            mail.select("inbox")

            # Search for emails from self with specific subject
            # We search for ALL UNSEEN emails from self, then filter by subject locally or use OR query
            # IMAP search is a bit limited, so let's do two searches or one broad one.
            # Let's simple do two searches for clarity.
            
            # 1. Add Article
            status, messages = mail.search(None, f'(FROM "{EMAIL_ADDRESS}" SUBJECT "Add Article" UNSEEN)')
            if status == "OK":
                for e_id in messages[0].split():
                    self.process_email(mail, e_id, "add")

            # 2. Mark Read
            status, messages = mail.search(None, f'(FROM "{EMAIL_ADDRESS}" SUBJECT "Mark Read" UNSEEN)')
            if status == "OK":
                for e_id in messages[0].split():
                    self.process_email(mail, e_id, "read")
            
            mail.close()
            mail.logout()
        except Exception as e:
            print(f"Error checking inbox: {e}")

    def process_email(self, mail, e_id, action):
        res, msg_data = mail.fetch(e_id, "(RFC822)")
        for response_part in msg_data:
            if isinstance(response_part, tuple):
                msg = email.message_from_bytes(response_part[1])
                
                # Extract Body
                body = ""
                if msg.is_multipart():
                    for part in msg.walk():
                        if part.get_content_type() == "text/plain":
                            body = part.get_payload(decode=True).decode()
                            break
                else:
                    body = msg.get_payload(decode=True).decode()
                
                # Extract URLs
                urls = re.findall(r'https?://(?:[-\w.]|(?:%[\da-fA-F]{2}))+', body)
                
                subject, encoding = decode_header(msg["Subject"])[0]
                if isinstance(subject, bytes):
                    subject = subject.decode(encoding if encoding else "utf-8")

                if urls:
                    print(f"[{action.upper()}] Found {len(urls)} URLs in '{subject}'")
                    for url in urls:
                        if action == "add":
                            print(f"Adding: {url}")
                            storage.add_article(url, description=f"From email: {subject}")
                        elif action == "read":
                            print(f"Marking as read: {url}")
                            count = storage.mark_as_read(url)
                            print(f"Marked {count} articles as read.")

    def send_weekly_digest(self):
        articles = storage.get_unread_articles()
        if not articles:
            print("No new articles to send.")
            return

        print(f"Sending digest with {len(articles)} articles.")
        
        msg = MIMEMultipart()
        msg["From"] = EMAIL_ADDRESS
        msg["To"] = EMAIL_ADDRESS
        msg["Subject"] = "Weekly Reading List Reminder"

        # Build HTML Body
        html = """
        <html>
          <body>
            <h2>Your Weekly Reading List</h2>
            <ul>
        """
        
        article_ids = []
        for art in articles:
            html += f'<li><a href="{art["url"]}">{art["url"]}</a><br><small>{art["description"]}</small></li>'
            article_ids.append(art['id'])
            
        html += """
            </ul>
            <p>Happy Reading!</p>
          </body>
        </html>
        """

        msg.attach(MIMEText(html, "html"))

        try:
            with smtplib.SMTP_SSL(SMTP_SERVER, 465) as server:
                server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
                server.send_message(msg)
            
            print("Email sent successfully.")
            storage.mark_as_sent(article_ids)
            
        except Exception as e:
            print(f"Error sending email: {e}")

if __name__ == "__main__":
    # Test run
    handler = EmailHandler()
    handler.check_for_new_articles()
    # handler.send_weekly_digest()
