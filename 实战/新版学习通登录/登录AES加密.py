import requests
import execjs

headers = {
    "Accept": "application/json, text/javascript, */*; q=0.01",
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
    "Connection": "keep-alive",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Origin": "https://passport2.xuexitong.com",
    "Referer": "https://passport2.xuexitong.com/login?fid=&newversion=true&refer=https%3A%2F%2Fi.xuexitong.com",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-origin",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0",
    "X-Requested-With": "XMLHttpRequest",
    "sec-ch-ua": "\"Chromium\";v=\"146\", \"Not-A.Brand\";v=\"24\", \"Microsoft Edge\";v=\"146\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\""
}
cookies = {
    "source": "\"\"",
    "route": "38ac858752aa1b02deb40f6abc4d204f",
    "retainlogin": "2",
    "JSESSIONID": "E0B9414CC46DE72DA279DD4244980652",
    "fid": "2401",
    "2401userinfo": "47cfb0decaadf37d21b322dc934c09fdc49d67c0c30ca5047c5a963e85f11099c7ad8cc34ee00f3f6f38cb958cf75533ccce5df9bb0c2247e7fafd565af53bf2",
    "2401UID": "361316904",
    "2401enc": "8C5B9DE8894E93BD95DFE7FE8C069F9E",
    "_uid": "361316904",
    "_d": "1774532056298",
    "UID": "361316904",
    "vc3": "dKryccKm1uLdf463HU3t%2BhDcMxdcV%2FAVaQXOLJD5v6pois9yjOpfEX3aYz4rlzdwXJnkwrsIe5xVMlDXxks6ueLb%2BvaggQ%2BI8Z%2BHzmpLOUfXe%2BLzXGaFTYJt2%2Bx0TlPZBaxLlmUNQGzJgStNWuyMCcQ2lo38bUQEjLgVmKpQvJY%3D34e713077bcf4ee5691322c78f7ff21b",
    "uf": "da0883eb5260151e5b714e8a11f97f73cb23b52c5db546394b6c47ca7facdb02049b605081903888ef0096d3322e28c281a6c9ddee30899fd807a544f7930b6aed1e6c11a143bb563b0339d97cdac4ba7243e46866c22f4b713028f1ec42bf71b1188854805578ccc030e52788dfcbf3e6007e777428fa9105af2f97bdaaf066e6a1bff467acd264a049728f5a4cdf564df7ff280fcb29d10d8a4c92b12beb4b3a80abc8d1f6962471943ee612bc087aae5af46d05a99736e7fafd565af53bf2",
    "cx_p_token": "bc855429c59a551c25929c855d11647a",
    "p_auth_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1aWQiOiIzNjEzMTY5MDQiLCJsb2dpblRpbWUiOjE3NzQ1MzIwNTYzMDAsImV4cCI6MTc3NTEzNjg1Nn0.GSJJkIyAYpRu4g4ENA56rNKmj9teMyaBVoA4ejvXZxQ",
    "xxtenc": "126824e9aa7b2f9d47378832c34c327a",
    "DSSTASH_LOG": "C_38-UN_1063-US_361316904-T_1774532056300"
}
url = "https://passport2.xuexitong.com/fanyalogin"

#js拿值
with open("登录AES加密.js", "r", encoding="utf-8") as f:#打开js
    js_code = f.read()

js = execjs.compile(js_code) #加载js

uname = js.call("encryptByAES",'19262641784')
password = js.call("encryptByAES",'#Ma5556663132')

data = {
    "fid": "-1",
    'uname': uname,
    'password': password,
    "refer": "https%3A%2F%2Fi.xuexitong.com",
    "t": "true",
    "forbidotherlogin": "0",
    "validate": "",
    "doubleFactorLogin": "0",
    "independentId": "0",
    "independentNameId": "0"
}

response = requests.post(url, headers=headers, cookies=cookies, data=data)

print(response.text)
print(response)
print(data)