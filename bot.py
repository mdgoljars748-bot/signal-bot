
import requests
import os
TOKEN = os.environ["TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]
r = requests.get("https://query1.finance.yahoo.com/v8/finance/chart/EURUSD=X?interval=5m&range=5d", headers={"User-Agent":"Mozilla/5.0"})
q = r.json()["chart"]["result"][0]["indicators"]["quote"][0]
c = [x for x in q["close"] if x]
def ema(n):
    k = 2/(n+1); e = c[0]
    for x in c: e = x*k + e*(1-k)
    return e
g = l = 0
for i in range(-14,0):
    d = c[i]-c[i-1]
    if d>0: g+=d
    else: l-=d
rsi = 100 if l==0 else 100-100/(1+g/l)
e9, e21, p = ema(9), ema(21), c[-1]
if e9>e21 and rsi<70: s="🟢 CALL / UP"
elif e9<e21 and rsi>30: s="🔴 PUT / DOWN"
else:
    print("WAIT, no message")
    raise SystemExit
msg = f"EUR/USD সিগন্যাল\n{s}\nদাম: {p:.5f}\nRSI: {rsi:.1f}\nসময়: 5 মিনিট"
print(requests.get(f"https://api.telegram.org/bot{TOKEN}/sendMessage", params={"chat_id":CHAT_ID,"text":msg}).text)
print(msg)
