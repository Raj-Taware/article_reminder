import schedule
import time
from email_handler import EmailHandler
import os
import sys

def job_check_inbox(handler):
    print(f"[{time.ctime()}] Checking inbox...")
    handler.check_for_new_articles()

def job_send_reminder(handler):
    print(f"[{time.ctime()}] Sending weekly reminder...")
    handler.send_weekly_digest()

import argparse

def main():
    parser = argparse.ArgumentParser(description="Weekly Article Reminder")
    parser.add_argument("--action", choices=["check", "send"], help="Run a specific action once and exit")
    args = parser.parse_args()

    print("Starting Weekly Article Reminder...")
    
    try:
        handler = EmailHandler()
    except ValueError as e:
        print(f"Configuration Error: {e}")
        print("Please check your .env file.")
        sys.exit(1)

    # CLI Mode (for GitHub Actions)
    if args.action == "check":
        job_check_inbox(handler)
        return
    elif args.action == "send":
        job_send_reminder(handler)
        return

    # Scheduler Mode (Local)
    schedule.every(10).minutes.do(job_check_inbox, handler)
    schedule.every().friday.at("17:00").do(job_send_reminder, handler)
    
    job_check_inbox(handler)

    print("Scheduler running. Press Ctrl+C to exit.")
    
    while True:
        schedule.run_pending()
        time.sleep(60)

if __name__ == "__main__":
    main()
