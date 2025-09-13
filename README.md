# pump-fun-bundle-launch-alert-bot
pump-fun-bundle-launch-alert-bot – A bot that detects token launches on Pump.fun where the bonding curve is filled in under 3 seconds, indicating the launch was bundled.
Features:

-Monitors Solana transfers via solana.fm API

-Uses Bitquery GraphQL API to check trades

-Detects tokens whose bonding curve fills in under 3 seconds

-Sends automatic alerts to Telegram chats/users

Requirements:

-Python 3.9+

-A Telegram Bot and chat IDs

-A Bitquery API Key

Dependencies: requests

Installation

Clone or download this repository.

git clone https://github.com/yourusername/pump-fun-bundle-launch-alert-bot.git
cd pump-fun-bundle-launch-alert-bot


Install dependencies:

pip install requests

Setup
1. Telegram Bot Token

Open BotFather
 in Telegram.

Run /newbot, choose a name and username.

Copy the bot token (it looks like 123456789:ABC-1234xyz).

Paste it into your code:

telegram_token = 'YOUR_TELEGRAM_BOT_TOKEN'

2. Telegram Chat IDs

You need the IDs of the chats/users where the bot should send alerts.

Add your bot to a group or send it a message in private.

Use this URL in your browser (replace TOKEN):

https://api.telegram.org/botTOKEN/getUpdates


Look in the JSON for "chat":{"id":123456789} – that’s your chat_id.

Put one or multiple IDs in your code:

chat_id = ['123456789', '-100987654321']

3. Bitquery API Key

Go to Bitquery
.

Create a free account and generate an API key in your dashboard.

Replace in code:

'X-API-KEY': 'YOUR_BITQUERY_API_KEY'
'Authorization': 'Bearer YOUR_BITQUERY_AUTH_TOKEN'   # optional if your key requires it

4. Solana.fm API

The code already uses the solana.fm endpoint:

https://api.solana.fm/v0/accounts/39azUYFWPz3VHgKCf3VChUwbpURdCHRxjWVowf5jUJjg/transfers?limit=6&page=1


This is the pump.fun address where liquidity events are tracked. You don’t need an API key for public queries.

Run the Bot

Start the bot:

python main.py


The bot will:

Query Solana transfers every 10 seconds

Detect when a bonding curve fills in < 3 seconds

Send an alert to all configured Telegram chats

Example Telegram Alert
Token was sniped: 9aC3ExmplEAddr355. Bonding curve is completed in less than 3 seconds

Notes

The bot runs forever (while True) – use screen, tmux, or systemd to keep it alive on a server.

Increase/decrease polling interval by changing:

time.sleep(10)


To add more recipients, just extend the chat_id list.
