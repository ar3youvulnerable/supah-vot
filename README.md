Supah Discord Bot
A small Discord bot starter based on the uploaded Python project. This safe starter includes:
scom — show available commands
sping — check bot latency
scheck [@member] — show basic account information
Bulk messaging, ghost-pinging, targeted harassment, and automatic deletion of another member's messages are not included.
Requirements
Python 3.10 or newer
A Discord application and bot created in the Discord Developer Portal
Setup
Download or clone this repository.
Install dependencies:
python -m pip install -r requirements.txt
Copy .env.example to .env.
Put your bot token in .env:
DISCORD_BOT_TOKEN=your_bot_token_here
In the Discord Developer Portal, open your application → Bot → enable Message Content Intent.
Invite the bot to your server using OAuth2 → URL Generator. Select the bot scope and only the permissions it needs to send messages and embed links.
Run the bot:
python bot.py
Security
Never upload your real bot token to GitHub.
Keep .env private. It is excluded by .gitignore.
If your token is ever exposed, reset it in the Discord Developer Portal immediately.
Do not use a bot to spam, harass, or disrupt other members.
GitHub upload
Create a new empty repository on GitHub. Then, from this project folder, run:
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
Replace the URL with your own repository URL.
