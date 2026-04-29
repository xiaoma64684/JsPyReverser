import requests


headers = {
    "Accept": "application/json, text/javascript, */*; q=0.01",
    "Accept-Language": "zh-CN,zh;q=0.9",
    "Connection": "keep-alive",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Origin": "https://passport2.chaoxing.com",
    "Referer": "https://passport2.chaoxing.com/login?fid=12&refer=http%3A%2F%2Fi.chaoxing.com%2Fbase%3Ft%3D1776924758354&space=2",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-origin",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36",
    "X-Requested-With": "XMLHttpRequest",
    "sec-ch-ua": "\"Google Chrome\";v=\"147\", \"Not.A/Brand\";v=\"8\", \"Chromium\";v=\"147\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\""
}
cookies = {
    "JSESSIONID": "4076EB05D681572C0E1AA60B19983B5A",
    "route": "8dfd6a50c03ca82e777f66522126acd1",
    "retainlogin": "2",
    "fid": "2401",
    "_uid": "361316904",
    "_d": "1776924790243",
    "UID": "361316904",
    "vc3": "X2f7CHIBkNFRpXFQQl%2BsPf9XQUnPADsr9MmQoh88GXqqOWeGbSxGv4U819L4cab2VS9RbvZpNb2GHo13c7A%2FIZztOT9UW8VT86sQ7Koxyj69JiUymhFk2O6N10wt3aNmXFXt77FIrevomCP2eKfAFdBd0Ni4l%2Boa7qwQibmQ680%3D9d0bf4466246f49b8e469d4c84a4b09c",
    "uf": "da0883eb5260151e5b714e8a11f97f73cb23b52c5db546394b6c47ca7facdb02891498ad03a042c316b3df0cb9005c4681a6c9ddee30899fd807a544f7930b6aed1e6c11a143bb563b0339d97cdac4ba7243e46866c22f4b713028f1ec42bf71b1188854805578cc246fb7bad5e217545683a982a1552eef090d24b0c0319d7d897f7037ffb4d932e48f9ca44f6baa754df7ff280fcb29d10d8a4c92b12beb4bdc620106e0d23fd3a4a9d00ee53de4a49c59960241e4c1c6e7fafd565af53bf2",
    "cx_p_token": "15610cc99de3f4fe6a518aa80f49367a",
    "p_auth_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1aWQiOiIzNjEzMTY5MDQiLCJsb2dpblRpbWUiOjE3NzY5MjQ3OTAyNDUsImV4cCI6MTc3NzUyOTU5MH0.xqlhpT5Iu9tfQW6Qa3WBDtTdUu7ibu3LbFyCR9jGbWI",
    "xxtenc": "126824e9aa7b2f9d47378832c34c327a",
    "DSSTASH_LOG": "C_38-UN_1063-US_361316904-T_1776924790245",
    "spaceFid": "2401",
    "spaceRoleId": "\"\"",
    "tl": "1"
}
url = "https://passport2.chaoxing.com/fanyalogin"
data = {
    "fid": "-1",
    "uname": "tJX6YJDqPELUqTSiP8teiA==",
    "password": "xQW7t2YJSH1fYwB6Kthx5Q==",
    "refer": "http%3A%2F%2Fi.chaoxing.com%2Fbase%3Ft%3D1776924758354",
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