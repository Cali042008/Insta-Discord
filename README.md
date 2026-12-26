# Insta-Discord

An Instagram to Discord bridge, so you can see Instagram messages on Discord.

## Why use this?

Social media can take up a big part of your life. If you desperately need to delete Instagram but don't want to miss out on your friends' messages, you can use this tool.

## Setup

1. Create a Discord server and a webhook.
2. Install the libraries:

   ```bash
   pip install instagrapi httpx python-dotenv
   ```

3. Make a `.env` file:

   ```env
   IG_USER='your_instagram_username'
   IG_PASS='your_instagram_password'
   THREAD_ID=''
   NAME='name_shown_for_your_own_messages'
   WEBHOOK='your_discord_webhook_url'
   ```

   Leave `THREAD_ID` empty. The script in step 5 fills it in for you.

4. Log in once (it asks for your 2FA code):

   ```bash
   python first_session.py
   ```

   If Instagram blocks the login, approve it in the app, wait a few minutes and run it again.

5. Choose the chat you want to receive messages from. It can be a person or a group:

   ```bash
   python find_chat.py
   ```

## Usage

Start the bridge. It checks for new messages every 3 to 5 minutes:

```bash
python server.py
```

To switch to another chat, stop the bridge, run `find_chat.py` again and restart it.

Only text messages and photos are sent. Reels, reactions and everything else are skipped.

## Personal touch

I added Harry Du Bois and Kim Kitsuragi as profile pictures for myself and for people the script doesn't recognise. Change them to your own liking in `insta_sender.py`.

## Warning

This tool breaches Instagram's Terms and Conditions, so **it can get you banned**. Never share your `.env` or `session.json` files.