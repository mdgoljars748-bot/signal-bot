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
        if e9>e21 and rsi<70: s="🟢 CALL / UP"
        elif e9<e21 and rsi>30: s="🔴 PUT / DOWN"
        else:
            print(name,"WAIT")
            continue
        msg = f"{name} সিগন্যাল\n{s}\nদাম: {p:.{dec}f}\nSupport: {support:.{dec}f}\nResistance: {resistance:.{dec}f}\nRSI: {rsi:.1f}\nসময়: 5 মিনিট"
        requests.get(f"https://api.telegram.org/bot{TOKEN}/sendMessage", params={"chat_id":CHAT_ID,"text":msg})
        print(msg)
    except Exception as e:
        print(name,e)
