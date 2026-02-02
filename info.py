import json
import yfinance as yf
import config
import dotenv
import os
import requests

def main_program():
    #webhook url
    dotenv.load_dotenv()
    webhook_url = os.getenv('WEBHOOK_URL')

    def line_of_message(symbol, to1d, to7d, to30d, is_header = False):
        emoji1 = ""
        emoji7 = ""
        emoji30 = ""
        space1 = config.SPACES-len(str(to1d))-1
        space7 = config.SPACES-len(str(to7d))-1
        space30 = config.SPACES-len(str(to30d))-1
        if is_header == False:
            if abs(to1d) > config.THRESHOLD_1D:
                if to1d > 0:
                    emoji1 = "🟢"
                elif to1d < 0:
                    emoji1 = "🔴"
                to1d = emoji1 + str(to1d)
                space1 -= 2
            
            if abs(to7d) > config.THRESHOLD_7D:
                if to7d > 0:
                    emoji7 = "🟢"
                elif to7d < 0:
                    emoji7 = "🔴"
                to7d = emoji7 + str(to7d)
                space7 -= 2

            if abs(to30d) > config.THRESHOLD_30D:
                if to30d > 0:
                    emoji30 = "🟢"
                elif to30d < 0:
                    emoji30 = "🔴"
                to30d = emoji30 + str(to30d)
                space30 -= 2

        col0 = f"{symbol}{(config.SPACES-len(symbol))*' '}"
        col1 = f"{space1*' '}{to1d}%"
        col2 = f"{space7*' '}{to7d}%"
        col3 = f"{space30*' '}{to30d}%"
        return f"{col0} |{col1} |{col2} |{col3}\n"

    #stocks listed in json
    with open('stocks.json', 'r') as f:
        data = json.load(f)
    stocks = [item['symbol'] for item in data]
    header = line_of_message("SYMBOL", "1D", "7D", "30D", True)

    message = f"```{header}{'-' * len(header)}\n"

    data = []
    df = yf.download(stocks, period='2mo') 
    for stock in stocks:
        P_today = round(df['Close'][stock].iloc[-1],2)
        P_1d = df['Close'][stock].iloc[-2]
        P_7d = df['Close'][stock].iloc[-8]
        P_30d = df['Close'][stock].iloc[-31]

        today_to_1d_change = round((P_today-P_1d)/P_1d * 100, 2)
        today_to_7d_change = round((P_today-P_7d)/P_7d * 100, 2)
        today_to_30d_change = round((P_today-P_30d)/P_30d * 100, 2)
        if abs(today_to_1d_change) >= config.THRESHOLD_1D or abs(today_to_7d_change) >= config.THRESHOLD_7D or abs(today_to_30d_change) >= config.THRESHOLD_30D:
            data.append(line_of_message(stock, today_to_1d_change, today_to_7d_change, today_to_30d_change))
            continue
    for dat in data:
        message += dat

    content = {}
    content["content"] = message+"```"
    response = requests.post(webhook_url, content)
    print(f"Response: {response}")
    