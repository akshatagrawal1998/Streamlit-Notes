import streamlit as st
import requests
import pandas as pd

st.title("💰 Cryptocurrency Price Tracker")

# Dropdown for popular coins
coins = ["bitcoin", "ethereum", "dogecoin", "solana", "cardano"]
selected_coin = st.selectbox("Select a cryptocurrency:", coins)

# Button to fetch prices
if st.button("Get Current Price"):
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={selected_coin}&vs_currencies=usd,inr"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        usd_price = data[selected_coin]['usd']
        inr_price = data[selected_coin]['inr']

        st.subheader(f"💹 {selected_coin.capitalize()} Prices")
        st.write(f"💵 USD: ${usd_price}")
        st.write(f"🇮🇳 INR: ₹{inr_price}")

    else:
        st.error("Unable to fetch data. Please try again later.")

# Optional: show price table for all coins
if st.checkbox("Show prices for all popular coins"):
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum,dogecoin,solana,cardano&vs_currencies=usd"
    response = requests.get(url)
    data = response.json()
    df = pd.DataFrame(data).T
    df.columns = ["USD Price"]
    st.dataframe(df)

st.caption("Data source: CoinGecko API")
