# Binance Futures Testnet Trading Bot

## 📌 Features
- Place MARKET and LIMIT orders
- Supports BUY and SELL
- CLI-based input
- Logging of requests and responses
- Error handling

## ⚙️ Setup

1. Clone repo
2. Install dependencies:
   pip install -r requirements.txt

3. Add your Binance Testnet API keys in bot/client.py

## 🚀 Usage

### MARKET Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

### LIMIT Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 60000

## 📝 Logs
Logs are stored in:
bot.log
## Note
Note: Orders may show "NEW" status due to Binance Futures Testnet behavior.