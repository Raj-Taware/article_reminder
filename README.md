# Weekly Article Reminder

A simple automation to manage your reading list via email.

## Setup

1. **Install Python**: Ensure you have Python installed.
2. **Install Dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```
3. **Configure Email**:
   - Open `.env` file.
   - `EMAIL_ADDRESS`: Already set to `rajmtaware@gmail.com`.
   - `EMAIL_PASSWORD`: **You must generate an App Password**.
     - Go to [Google Account Security](https://myaccount.google.com/security).
     - Enable 2-Step Verification if not already on.
     - Search for "App Passwords".
     - Create one for "Mail" on your device.
     - Paste the 16-character code into `.env`.

## Usage

### Local Mode (Always Running)
1.  **Run the Script**:
    ```powershell
    python main.py
    ```
2.  Keep the window open.

### GitHub Actions (Cloud Mode)
This project is configured to run automatically on GitHub.

1.  **Push to GitHub**: Upload this code to a new valid GitHub repository.
2.  **Add Secrets**:
    - Go to **Settings > Secrets and variables > Actions**.
    - Add `EMAIL_ADDRESS`: `rajmtaware@gmail.com`
    - Add `EMAIL_PASSWORD`: Your App Password.
3.  **Enable Actions**: Go to the **Actions** tab and ensure workflows are enabled.
4.  **Done!**
    - The `check` job runs every 20 minutes.
    - The `send` job runs every Friday at ~5:30 PM IST.
    - `articles.json` will be automatically updated in your repo when new articles are added.

## Functional Usage
1. **Add Articles**:
   - Send an email to **rajmtaware@gmail.com**.
   - **Subject**: `Add Article`.
   - **Body**: Paste any number of URLs.
   - The script will extract all links found in the email body.

2. **Weekly Reminder**:
   - Every Friday, you receive a digest of unread articles.
   - **Note**: Articles **stay in this list** every week until you mark them as read.

3. **Mark as Read**:
   - To remove an article from your list:
   - Send an email to **rajmtaware@gmail.com**.
   - **Subject**: `Mark Read`.
   - **Body**: Paste the URL(s) you have finished reading.
   - They will be removed from the next weekly reminder.
