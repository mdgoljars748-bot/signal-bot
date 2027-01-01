import requests
import os
TOKEN = os.environ["TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]
markets = [("EUR/USD","EURUSD=X",5),("GBP/USD","GBPUSD=X",5),("USD/JPY","USDJPY=X",3),("Gold","GC=F",2)]
for name,sym,dec in markets:
    try:
        r = requests.get(f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?interval=5m&range=5d", headers={"User-Agent":"Mozilla/5.0"})
        q = r.json()["chart"]["result"][0]["indicators"]["quote"][0]
        c = [x for x in q["close"] if x]
        h = [x for x in q["high"] if x]
        l = [x for x in q["low"] if x]
        support = min(l[-50:])
        resistance = max(h[-50:])
        def ema(n):
            k = 2/(n+1); e = c[0]
            for x in c: e = x*k + e*(1-k)
            return e
        g = lo = 0
        for i in range(-14,0):
            d = c[i]-c[i-1]
            if d>0: g+=d
            else: lo-=d
        rsi = 100 if lo==0 else 100-100/(1+g/lo)
        e9, e21, p = ema(9), ema(21), c[-1]
        rng = resistance-support
        pos = 0.5 if rng==0 else (p-support)/rng
        if e9>e21 and rsi<70:
            s="🟢 CALL / UP"
            karon="Trend উপরে আছে"
            if pos<0.3: karon+=", দাম Support এর কাছে"
            elif pos>0.8: karon+=", কিন্তু দাম Resistance এর কাছে, সাবধান"
            if rsi>60: karon+=", RSI একটু বেশি"
        elif e9<e21 and rsi>30:
            s="🔴 PUT / DOWN"
            karon="Trend নিচে আছে"
            if pos>0.7: karon+=", দাম Resistance এর কাছে"
            elif pos<0.2: karon+=", কিন্তু দাম Support এর কাছে, সাবধান"
            if rsi<40: karon+=", RSI একটু কম"
        else:
            print(name,"WAIT")
            continue
        msg = f"{name} সিগন্যাল\n{s}\nকারণ: {karon}\nদাম: {p:.{dec}f}\nSupport: {support:.{dec}f}\nResistance: {resistance:.{dec}f}\nRSI: {rsi:.1f}\nসময়: 5 মিনিট"
        requests.get(f"https://api.telegram.org/bot{TOKEN}/sendMessage", params={"chat_id":CHAT_ID,"text":msg})
        print(msg)
    except Exception as e:
        print(name,e)
