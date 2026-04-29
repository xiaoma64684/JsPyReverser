import requests
import execjs

headers = {
    "accept": "application/json, text/plain, */*",
    "accept-language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
    "priority": "u=1, i",
    "referer": "https://www.qcc.com/",
    "sec-ch-ua": "\"Not:A-Brand\";v=\"99\", \"Microsoft Edge\";v=\"145\", \"Chromium\";v=\"145\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36 Edg/145.0.0.0",
    "x-pid": "cb2359d8e853d4e05f3bbd3830a44625",
    "x-requested-with": "XMLHttpRequest"
}
cookies = {
    "qcc_did": "047ec1e4-03c0-42c2-823e-f3802ab831af",
    "_c_WBKFRo": "abNZ0cJq8fqlY8HxeTl8dMjsQIK06YuEwkPptjav",
    "UM_distinctid": "19ce25916078f3-097f7077a288868-4c657b58-168000-19ce25916081dad",
    "acw_tc": "76b20f4717734664783028761e9c5462adea8b02d898261041d0afab97fbf6",
    "QCCSESSID": "f8af62167d4a5b90dbdece54b0",
    "CNZZDATA1254842228": "1944079738-1773324015-https%253A%252F%252Fwww.bing.com%252F%7C1773466479"
}
url = "https://www.qcc.com/api/home/getNewsFlash"
params = {
    "firstRankIndex": "1",
    "lastRankIndex": "0",
    "lastRankTime": "",
    "pageSize": "1"
}


#js拿值
with open("HAMC-SHA512企查查瀑布流.js", "r", encoding="utf-8") as f:#打开js
    js_code = f.read()

js = execjs.compile(js_code) #加载js

#cookie 加密参数解析
url2 = "/api/home/getNewsFlash?"
for key in params:
    url2 += key + "=" + params[key] + "&"
url2 = url2.rstrip("&")
header_add = js.call("jm",url2)
headers.update(header_add)
#模拟请求
response = requests.get(url, headers=headers, cookies=cookies, params=params)

print(response.text)
print(response)
