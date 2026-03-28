from binance.client import Client

API_KEY = "zwQFTDoyeArSKedT9vRWbBYA7dWmwFqi2cDLeHDPw0AJ3t2pkoek2Jy2tcKWKsUK"
API_SECRET = "ISTj2Ww9Q7cPeyEbkPxc1GInh6Qns1yBMEILgitOkek7uKTAfoZoSyLUU3UUxmTf"

client = Client(API_KEY, API_SECRET,testnet=True)

# Important: Use Futures Testnet
client.FUTURES_URL = "https://testnet.binancefuture.com"