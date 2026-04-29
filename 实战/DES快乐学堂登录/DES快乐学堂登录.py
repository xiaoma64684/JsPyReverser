import requests


headers = {
    "accept": "*/*",
    "accept-language": "zh-CN,zh;q=0.9",
    "priority": "u=1, i",
    "referer": "https://www.91118.com/Passport/Account/Login",
    "sec-ch-ua": "\"Chromium\";v=\"146\", \"Not-A.Brand\";v=\"24\", \"Google Chrome\";v=\"146\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36",
    "x-requested-with": "XMLHttpRequest"
}
cookies = {
    "ASP.NET_SessionId": "cf2qtnigyy3kpb4aytnjeoo5"
}
url = "https://www.91118.com/passport/Account/LoginPost"
params = {
    "r": "0.6913602456714224",
    "kds": "yes",
    "username": "admin",
    "pass": "nqJaBewPqcY=",
    "recordPwd": "1",
    "ckcode": "0945",
    "fscode": "klxt",
    "invite": ""
}
response = requests.get(url, headers=headers, cookies=cookies, params=params)

print(response.text)
print(response)