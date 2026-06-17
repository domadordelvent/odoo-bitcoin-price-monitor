from fastapi import FastAPI
import requests

app = FastAPI(title="Bitcoin Price API")


@app.get("/")
def root():
    return {"message": "Bitcoin Price API is running"}


@app.get("/bitcoin/price")
def bitcoin_price():

    url = (
        "https://api.coingecko.com/api/v3/simple/price"
        "?ids=bitcoin"
        "&vs_currencies=eur"
        "&include_24hr_change=true"
    )

    response = requests.get(url, timeout=10)
    data = response.json()

    return {
        "price": data["bitcoin"]["eur"],
        "change_24h": round(data["bitcoin"]["eur_24h_change"], 2)
    }
