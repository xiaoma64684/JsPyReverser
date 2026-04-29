import requests


headers = {
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "zh-CN,zh;q=0.9",
    "Cache-Control": "no-cache",
    "Connection": "keep-alive",
    "Content-Length": "0",
    "Origin": "https://jwmv.hnkjxy.net.cn",
    "Referer": "https://jwmv.hnkjxy.net.cn/sjd/",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-origin",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36",
    "sec-ch-ua": "\"Chromium\";v=\"146\", \"Not-A.Brand\";v=\"24\", \"Google Chrome\";v=\"146\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "token": "eyJhbGciOiJIUzUxMiJ9.eyJhdWQiOiIyNDUxMDIwMzEyMDEiLCJleHAiOjE3NzU4NDkxODA2MDQsImlhdCI6MTc3NTgzNDc4MDYwNH0.Qn_MP6TSjos_9dj5etVeEbiQKsswkkx-kfuyUcgj0BRHduZrtJl4jygycpQh2DAG-Fz8jrvLdTnEWdVlQPK47w"
}
url = "https://jwmv.hnkjxy.net.cn/bzb_njwhd/student/curriculum"
params = {
    "week": "",
    "kbjcmsid": ""
}
response = requests.post(url, headers=headers,  params=params)

print(response.text)
print(response)