import websocket
import json
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

prices = []  # store live prices

# ---------------------------
# 1. WebSocket event callbacks
# ---------------------------
def on_message(ws, message):
    global prices
    data = json.loads(message)
    price = float(data['p'])     # live price
    prices.append(price)         # store price


def on_error(ws, error):
    print("Error:", error)


def on_close(ws, close_status_code, close_msg):
    print("WebSocket closed")


def on_open(ws):
    print("WebSocket connected")


# ---------------------------------
# 2. Start WebSocket in background
# ---------------------------------
socket = "wss://stream.binance.com:9443/ws/btcusdt@trade"
ws = websocket.WebSocketApp(socket, on_message=on_message,
                            on_error=on_error, on_close=on_close)
ws.on_open = on_open

import threading
wst = threading.Thread(target=ws.run_forever)
wst.daemon = True
wst.start()


# ---------------------------------
# 3. Live Matplotlib Updater
# ---------------------------------
plt.style.use("ggplot")
fig, ax = plt.subplots()
line, = ax.plot([], [], linewidth=2)

def update(frame):
    if len(prices) == 0:
        return line

    line.set_data(range(len(prices)), prices)
    
    ax.set_xlim(0, len(prices))
    ax.set_ylim(min(prices) - 5, max(prices) + 5)
    ax.set_title("🔥 Live BTC Price")
    ax.set_xlabel("Time (ticks)")
    ax.set_ylabel("Price (USDT)")
    return line

ani = FuncAnimation(fig, update, interval=200)  # update every 200ms
plt.show()
