import requests
import json
import time
from datetime import datetime

# Telegram tokens and chat's IDs
telegram_token = ''
chat_id = ['', '']  


def send_telegram_message(message):
    url = f"https://api.telegram.org/bot{telegram_token}/sendMessage"
    
    for user_id in chat_id:
        payload = {
            'chat_id': user_id,
            'text': message
        }
        response = requests.post(url, data=payload)

        print(f"Telegram API response for user {user_id}: {response.status_code}, {response.text}")
        
        if response.status_code == 200:
            print(f"The message was successfully sent to the user {user_id}: {message}")
        else:
            print(f"Error sending a message to the user {user_id}: {response.status_code}, {response.text}")


url_transfers = "https://api.solana.fm/v0/accounts/39azUYFWPz3VHgKCf3VChUwbpURdCHRxjWVowf5jUJjg/transfers?limit=6&page=1"
last_token = None


def check_token_conditions(token_contract):
    url = "https://streaming.bitquery.io/eap"
    
    payload = json.dumps({
        "query": "query pumpfunTokenLatestTrades($token: String) {\n  Solana {\n    DEXTradeByTokens(\n      orderBy: {descending: Block_Time}\n      limit: {count: 100}\n      where: {Trade: {Currency: {MintAddress: {is: $token}}, Price: {gt: 0}, Dex: {ProtocolName: {is: \"pump\"}}}, Transaction: {Result: {Success: true}}}\n    ) {\n      Block {\n        allTime: Time\n      }\n      Trade {\n        Account {\n          Address\n          Owner\n        }\n        Price\n        Amount\n      }\n    }\n  }\n}\n",
        "variables": f"{{\n  \"token\": \"{token_contract}\"\n}}"
    })
    headers = {
        'Content-Type': 'application/json',
        'X-API-KEY': 'BQYIN8vQ6jz1HcnAudPCV6FQcO9gfmyn',
        'Authorization': 'Bearer ory_at_BADuMkD2iac3YM3HaZ5YyitmfpSwYuyz6MWzuKhThKI.cpidwPDOzCv83_dMjzYE0G6q2sf8ziQg68e0FP-FAKg'
    }

    response = requests.post(url, headers=headers, data=payload)

    try:
        data = response.json()
    except ValueError as e:
        print("JSON processing error:", e)
        return False

    trades = data.get("data", {}).get("Solana", {}).get("DEXTradeByTokens", [])
    
    if not trades:
        print("No transactions found.")
        return False

    first_trade = trades[-1]
    last_trade = trades[0]

    first_time = first_trade["Block"]["allTime"]
    last_time = last_trade["Block"]["allTime"]

    first_time_dt = datetime.strptime(first_time, "%Y-%m-%dT%H:%M:%SZ")
    last_time_dt = datetime.strptime(last_time, "%Y-%m-%dT%H:%M:%SZ")

    time_diff = (last_time_dt - first_time_dt).total_seconds()

    print(f"Time of the first transaction: {first_time_dt}")
    print(f"Time of the last transaction: {last_time_dt}")
    print(f"Time difference: {time_diff} seconds")

    if time_diff < 3:
        return True  
    else:
        return False


def check_transfers():
    global last_token
    response = requests.get(url_transfers)

    if response.status_code == 200:
        data = response.json()["results"]
        
        for transaction in data:
            for entry in transaction["data"]:
                if (entry["instructionIndex"] == 2 and
                    entry["innerInstructionIndex"] == 0 and
                    entry["action"] == "transfer" and
                    entry["status"] == "Successful" and
                    entry["destination"] == "39azUYFWPz3VHgKCf3VChUwbpURdCHRxjWVowf5jUJjg" and
                    entry["amount"] == 206900000000000):
                    
                    current_token = entry["token"]
                    if current_token != last_token:
                        print(f'Token address: {current_token}')
                        
                        if check_token_conditions(current_token):
                            message = f"Token was sniped: {current_token}. Bonding curve is completed in less than 3 seconds"
                            send_telegram_message(message)
                        
                        last_token = current_token
    else:
        print("Couldn't get data from API")


while True:
    check_transfers()
    time.sleep(10)
