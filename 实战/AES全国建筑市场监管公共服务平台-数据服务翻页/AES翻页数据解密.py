import requests
import execjs


# 读取并执行 JS
with open("AES翻页数据解密.js", "r", encoding="utf-8") as f:
    js_code = f.read()
js = execjs.compile(js_code)

headers = {
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
    "Connection": "keep-alive",
    "Referer": "https://jzsc.mohurd.gov.cn/data/company",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-origin",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0",
    "accessToken;": "",
    "sec-ch-ua": "\"Chromium\";v=\"146\", \"Not-A.Brand\";v=\"24\", \"Microsoft Edge\";v=\"146\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "timeout": "30000",
    "v": "231012"
}
cookies = {
    "Hm_lvt_b1b4b9ea61b6f1627192160766a9c55c": "1774800368,1774801481,1774850932,1774965421",
    "HMACCOUNT": "790DAEA20FEF842C",
    "Hm_lpvt_b1b4b9ea61b6f1627192160766a9c55c": "1774965775"
}
url = "https://jzsc.mohurd.gov.cn/APi/webApi/dataservice/query/comp/list"
params = {
    "pg": "3",#页数
    "pgsz": "1",
    "total": "450"
}
response = requests.get(url, headers=headers, cookies=cookies, params=params)

#数据量大保存到txt送给js
# 写入数据（会覆盖原有内容）
with open("1.txt", "w", encoding="utf-8") as f:
    f.write(response.text)

#js解密
response_AES = js.call("c")
print(response_AES)