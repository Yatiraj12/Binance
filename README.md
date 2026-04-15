## Demo Output

Example successful execution:

- MARKET order executed
- LIMIT order executed
- Logs generated in logs/app.log


# Trading Bot - Binance Futures Testnet

## Setup

1. Clone repo
2. Install dependencies:
   pip install -r requirements.txt

3. Set API keys:
   export BINANCE_API_KEY=your_key
   export BINANCE_API_SECRET=your_secret

## Run Examples

### Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

### Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 30000

## Features
- MARKET & LIMIT orders
- BUY & SELL support
- CLI input
- Logging
- Error handling

## Logs
Check logs/app.log
