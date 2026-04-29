import requests


headers = {
    "^Accept": "*/*^",
    "^Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6^",
    "^Connection": "keep-alive^",
    "^Content-Type": "text/plain^",
    "^Origin": "https://i.fkw.com^",
    "^Referer": "https://i.fkw.com/?_ta=3800^",
    "^Sec-Fetch-Dest": "empty^",
    "^Sec-Fetch-Mode": "cors^",
    "^Sec-Fetch-Site": "same-site^",
    "^User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36 Edg/145.0.0.0^",
    "^X-Requested-With": "XMLHttpRequest^",
    "^sec-ch-ua": "^\\^Not:A-Brand^^;v=^\\^99^^, ^\\^Microsoft",
    "^sec-ch-ua-mobile": "?0^",
    "^sec-ch-ua-platform": "^\\^Windows^^^",
    "^accept": "image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8^",
    "^accept-language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6^",
    "^priority": "u=1, i^",
    "^referer": "https://fe.508sys.com/faitest_1_4/css/faitest.min.css?v=202109281937^",
    "^sec-fetch-dest": "image^",
    "^sec-fetch-mode": "no-cors^",
    "^sec-fetch-site": "cross-site^",
    "^sec-fetch-storage-access": "active^",
    "^user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36 Edg/145.0.0.0^",
    "^Sec-Fetch-Storage-Access": "active^"
}
cookies = {
    "^_cliid": "Be3CgfvwIP68iP_v",
    "Hm_lvt_26126ee052ae4ad30a36da928aff7654": "1772180527",
    "Hm_lpvt_26126ee052ae4ad30a36da928aff7654": "1772180527",
    "HMACCOUNT": "790DAEA20FEF842C",
    "first_ta": "3800",
    "_ta": "3800",
    "_tp": "-",
    "_newUnion": "0",
    "_kw": "0",
    "_vid_url": "https^%^3A^%^2F^%^2Fwww.fkw.com^%^2F",
    "_s_pro": "www.fkw.com^%^2F",
    "_c_pro": "www.fkw.com^%^2F",
    "reg_sid": "0",
    "ss_ta": "3800",
    "innerFlag": "1",
    "_pykey_": "8708015b-2b19-5e56-89d0-1d2eb6a99fe4",
    "_faiHeDistictId": "67278c379d0b452d",
    "loginReferer": "https://www.fkw.com/",
    "loginComeForm": "fkjz",
    "wxRegBiz": "none",
    "_faiHeSesPvStep": "1",
    "_cliid": "Be3CgfvwIP68iP_v",
    "_FSESSIONID": "",
    "loginSign": "^"
}
url = "https://i.fkw.com/ajax/login_h.jsp"
params = {
    "dogSrc": "3^"
}
data = {
    "^cacct": "123456^",
    "sacct": [
        "^",
        "^"
    ],
    "pwd": [
        "e10adc3949ba59abbe56e057f20f883e^",
        "e10adc3949ba59abbe56e057f20f883e^"
    ],
    "autoLogin": [
        "false^",
        "false^"
    ],
    "staffLogin": [
        "false^",
        "false^"
    ],
    "bizType": [
        "5^",
        "5^"
    ],
    "dogId": [
        "0^",
        "0^"
    ],
    "fromsite": [
        "false^",
        "false^"
    ],
    "cmd": [
        "loginCorpNews^^cacct=123456^",
        "loginCorpNews^^^{^\\^bss^^:4,^\\^bssKey^^:^\\^ALihhLoGCAEQBBoHWzEsMyw1XSIJ6ZKf55Sz5qC5^^,^\\^appKey^^:1,^\\^version^^:^\\^1.0.1^^^}^^^{^\\^appKey^^:1,^\\^et^^:6,^\\^bss^^:4,^\\^bssKey^^:^\\^ALihhLoGCAEQBBoHWzEsMyw1XSIJ6ZKf55Sz5qC5^^,^\\^version^^:^\\^1.0.1^^,^\\^vi^^:^\\^eyJzIjoxMCwibCI6MjMxLCJkeSI6NTE5LCJ1eSI6NTAyLCJ0IjpbWzk4NCw3OTMsMTc3MjE4MTMxMDM0OSwwLDBdLFs2MDgsNDgwLDE3NzIxODEzMTA4NTIsMCwwXSxbNjI0LDUxOSwxNzcyMTgxMzExMDYwLDEsMV0sWzYyNCw1MjAsMTc3MjE4MTMxMTA5NCwyLDFdLFs2MjUsNTIwLDE3NzIxODEzMTExMDIsMiwxXSxbNjI2LDUyMCwxNzcyMTgxMzExMTA0LDIsMV0sWzYyNyw1MjAsMTc3MjE4MTMxMTEwNiwyLDFdLFs2MjgsNTIwLDE3NzIxODEzMTExMDksMiwxXSxbNjI5LDUyMCwxNzcyMTgxMzExMTA5LDIsMV0sWzYyOSw1MTksMTc3MjE4MTMxMTExMCwyLDFdLFs2MzAsNTE5LDE3NzIxODEzMTExMTEsMiwxXSxbNjMxLDUxOSwxNzcyMTgxMzExMTEyLDIsMV0sWzYzMiw1MTksMTc3MjE4MTMxMTExMywyLDFdLFs2MzMsNTE4LDE3NzIxODEzMTExMTUsMiwxXSxbNjM0LDUxOCwxNzcyMTgxMzExMTE2LDIsMV0sWzYzNSw1MTgsMTc3MjE4MTMxMTExNiwyLDFdLFs2MzYsNTE4LDE3NzIxODEzMTExMTcsMiwxXSxbNjM3LDUxOCwxNzcyMTgxMzExMTE4LDIsMV0sWzYzOSw1MTgsMTc3MjE4MTMxMTExOSwyLDFdLFs2NDAsNTE4LDE3NzIxODEzMTExMjAsMiwxXSxbNjQxLDUxOCwxNzcyMTgxMzExMTIyLDIsMV0sWzY0Myw1MTgsMTc3MjE4MTMxMTEyMiwyLDFdLFs2NDUsNTE4LDE3NzIxODEzMTExMjMsMiwxXSxbNjQ2LDUxNywxNzcyMTgxMzExMTI0LDIsMV0sWzY0OCw1MTcsMTc3MjE4MTMxMTEyNSwyLDFdLFs2NTAsNTE3LDE3NzIxODEzMTExMjYsMiwxXSxbNjUxLDUxNywxNzcyMTgxMzExMTI3LDIsMV0sWzY1Myw1MTcsMTc3MjE4MTMxMTEyOCwyLDFdLFs2NTUsNTE3LDE3NzIxODEzMTExMjksMiwxXSxbNjU3LDUxNSwxNzcyMTgxMzExMTMwLDIsMV0sWzY1OSw1MTUsMTc3MjE4MTMxMTEzMSwyLDFdLFs2NjEsNTE1LDE3NzIxODEzMTExMzIsMiwxXSxbNjYzLDUxNCwxNzcyMTgxMzExMTMzLDIsMV0sWzY2NSw1MTQsMTc3MjE4MTMxMTEzNCwyLDFdLFs2NjcsNTE0LDE3NzIxODEzMTExMzUsMiwxXSxbNjcwLDUxNCwxNzcyMTgxMzExMTM2LDIsMV0sWzY3Miw1MTQsMTc3MjE4MTMxMTEzNywyLDFdLFs2NzUsNTE0LDE3NzIxODEzMTExMzgsMiwxXSxbNjc3LDUxNCwxNzcyMTgxMzExMTM5LDIsMV0sWzY3OSw1MTQsMTc3MjE4MTMxMTE0MCwyLDFdXSwidmFsaWRhdGVTaWduIjoiQWdwb2NVcHJha28yWlZaSUNnOHlNak11TVRBeExqRTFOeTR5TXpJUUFSb0dNVFl6TlRBNCJ9^^^}^"
    ]
}
response = requests.post(url, headers=headers, cookies=cookies, params=params, data=data)

print(response.text)
print(response)