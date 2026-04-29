import requests

#js拿值
import execjs

with open("SHA1+MD5财联社头条瀑布流.js", "r", encoding="utf-8") as f:
    js_code = f.read()

js = execjs.compile(js_code)

lasttime = js.call("lt")
sign = js.call("sg")

#模拟请求
headers = {
    "^Accept": "application/json, text/plain, */*^",
    "^Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6^",
    "^Connection": "keep-alive^",
    "^Content-Type": "application/json;charset=utf-8^",
    "^If-None-Match": "W/^\\^41f-bUdO//5l3Sp9wmu3UxZeC7mKBGg^^^",
    "^Referer": "https://www.cls.cn/depth?id=1000^",
    "^Sec-Fetch-Dest": "empty^",
    "^Sec-Fetch-Mode": "cors^",
    "^Sec-Fetch-Site": "same-origin^",
    "^User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36 Edg/145.0.0.0^",
    "^sec-ch-ua": "^\\^Not:A-Brand^^;v=^\\^99^^, ^\\^Microsoft",
    "^sec-ch-ua-mobile": "?0^",
    "^sec-ch-ua-platform": "^\\^Windows^^^"
}
cookies = {
    "^_c_WBKFRo": "vede69a4NLMTKGo0qQ6i4L5AFcbo1KotCyYGHtKb",
    "HWWAFSESID": "5161676dc35bb079b6",
    "HWWAFSESTIME": "1772599136624",
    "hasTelegraphNotification": "on",
    "hasTelegraphRemind": "on",
    "hasTelegraphSound": "on",
    "vipNotificationState": "on",
    "Hm_lvt_fa5455bb5e9f0f260c32a1d45603ba3e": "1772271271,1772599137",
    "HMACCOUNT": "790DAEA20FEF842C",
    "Hm_lpvt_fa5455bb5e9f0f260c32a1d45603ba3e": "1772603016^"
}
url = "https://www.cls.cn/nodeapi/updateTelegraphList"
params = {
    "app": "CailianpressWeb^",
    "hasFirstVipArticle": "1^",
    "lastTime": f"{lasttime}",
    "os": "web^",
    "rn": "20^",
    "subscribedColumnIds": "^",
    "sv": "8.4.6^",
    "sign": f"{sign}"
}
response = requests.get(url, headers=headers, cookies=cookies, params=params)

print(response.text)
print(response)