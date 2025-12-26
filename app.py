from flask import Flask
import requests, threading, time

app = Flask(__name__)

# List of URLs to request
URLS = [
    "https://opinionnet.onrender.com/",
    "https://request_automation.render.com/"   # add more if needed
]

# Dictionary to store last status and time for each URL
last_results = {url: {"status": None, "time": None} for url in URLS}

def request_loop():
    global last_results
    while True:
        for url in URLS:
            try:
                r = requests.get(url, timeout=30)
                last_results[url]["status"] = r.status_code
                last_results[url]["time"] = time.ctime()
                print(f"Requested {url} | Status: {r.status_code} | Time: {last_results[url]['time']}")
            except Exception as e:
                last_results[url]["status"] = f"Error: {e}"
                last_results[url]["time"] = time.ctime()
                print(f"Request failed for {url}: {e} | Time: {last_results[url]['time']}")
        time.sleep(900)  # 15 minutes (900 seconds)

# Background thread starts when the app imports
threading.Thread(target=request_loop, daemon=True).start()

@app.route("/")
def home():
    # Build HTML dynamically for all URLs
    rows = ""
    for url, info in last_results.items():
        if info["status"] and info["time"]:
            rows += f"<p><b>{url}</b><br>Last requested: {info['time']}<br>Last response: {info['status']}</p>"
        else:
            rows += f"<p><b>{url}</b><br>No requests made yet.</p>"

    return f"""
    <html>
    <head>
        <style>
            body {{
                margin: 0;
                height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #667eea, #764ba2);
            }}
            .container {{
                text-align: center;
                background: rgba(150, 205, 200, 0.95);
                padding: 40px;
                border-radius: 15px;
                box-shadow: 0 8px 20px rgba(0,0,0,0.2);
                max-width: 600px;
                width: 90%;
            }}
            h2 {{
                color: #333;
                margin-bottom: 20px;
            }}
            p {{
                font-size: 16px;
                color: #444;
                margin: 15px 0;
                line-height: 1.5;
            }}
            b {{
                color: #222;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h2>Background Requester</h2>
            {rows}
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(port=5000, debug=True)