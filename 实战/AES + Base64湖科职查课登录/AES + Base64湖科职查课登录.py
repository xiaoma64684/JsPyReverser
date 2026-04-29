import requests
import execjs

username = "245102031201"
password = "#Ma5556663132"
headers = {
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
    "Cache-Control": "no-cache",
    "Connection": "keep-alive",
    "Content-Length": "0",
    "Origin": "https://jwmv.hnkjxy.net.cn",
    "Referer": "https://jwmv.hnkjxy.net.cn/sjd/",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-origin",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0",
    "sec-ch-ua": "\"Chromium\";v=\"146\", \"Not-A.Brand\";v=\"24\", \"Microsoft Edge\";v=\"146\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
}
url = "https://jwmv.hnkjxy.net.cn/bzb_njwhd/login"


#js拿值
with open("AES + Base64湖科职查课登录.js", "r", encoding="utf-8") as f:#打开js
    js_code = f.read()

js = execjs.compile(js_code) #加载js
params_pwd = js.call("encrypted",password)

params = {
    "userNo": username,
    "pwd": params_pwd,
    "encode": "1",
    "captchaData": "",
    "codeVal": ""
}

response = requests.post(url, headers=headers, params=params)

print(response.text)
print(response)