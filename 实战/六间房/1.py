import requests

headers = {
    "^accept": "*/*^",
    "^accept-language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6^",
    "^referer": "https://v.6.cn/^",
    "^sec-ch-ua": "^\\^Not:A-Brand^^;v=^\\^99^^, ^\\^Microsoft",
    "^sec-ch-ua-mobile": "?0^",
    "^sec-ch-ua-platform": "^\\^Windows^^^",
    "^sec-fetch-dest": "script^",
    "^sec-fetch-mode": "no-cors^",
    "^sec-fetch-site": "same-site^",
    "^user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36 Edg/145.0.0.0^"
}
cookies = {
    "^shrek_reft": "0^%^7C177310712419870",
    "shrek": "B6177310712467881^%^7C177310712419870^%^7C0",
    "_tracing": "index_c-head_userpanel^%^7C^%^7C118594289-0^%^7C^%^7C^"
}
url = "https://ssologin.6.cn/sso/prelogin.php"
params = {
    "username": "admin^",
    "domain": "v.6.cn^",
    "c": "1^",
    "_": "1773113695422^"
}
response = requests.get(url, headers=headers, cookies=cookies, params=params)

print(response.text)
print(response)