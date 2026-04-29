#查找抢答
import requests

classId = '144560682'#班级ID
courseId = '262662211' #课程编号

session = requests.Session()

headers_chazhao = {
    "Accept": "*/*",
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
    "Connection": "keep-alive",
    "Referer": "https://mobilelearn.xuexitong.com/page/active/stuActiveList?courseid=257244681&clazzid=132292375&cpi=429584253&ut=s&t=1774534235249&stuenc=dc13dd094915c8d003915fbd6aebca1b&fid=0",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-origin",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0",
    "X-Requested-With": "XMLHttpRequest",
    "sec-ch-ua": "\"Chromium\";v=\"146\", \"Not-A.Brand\";v=\"24\", \"Microsoft Edge\";v=\"146\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\""
}

cookies_chazhao = {
    "source": "\"\"",
    "fid": "2401",
    "2401userinfo": "47cfb0decaadf37d21b322dc934c09fdc49d67c0c30ca5047c5a963e85f11099c7ad8cc34ee00f3f6f38cb958cf75533ccce5df9bb0c2247e7fafd565af53bf2",
    "2401UID": "361316904",
    "2401enc": "8C5B9DE8894E93BD95DFE7FE8C069F9E",
    "_uid": "361316904",
    "UID": "361316904",
    "xxtenc": "126824e9aa7b2f9d47378832c34c327a",
    "_d": "1774532056927",
    "vc3": "CYIWBeuy%2Fa2GVuvxFMWzCCH%2FE8ND1XsGrgBos5epCgrUQCM9p%2FUrRGFoBaHwbCIcgcFgLWwqu0bTeYQY7aUSRdkDxPVrKVVYBBSGhjlNhwmGSz3kBp3GRCANka0poitxNXSXQcVbiLfdu1N7rJRMoiCz20DrrdtOMInOJwMxVdI%3Da3c9412a10355b2a6eb7f85e99d18267",
    "uf": "da0883eb5260151e5b714e8a11f97f73cb23b52c5db546394b6c47ca7facdb02049b605081903888afac5719ec8d736781a6c9ddee30899fd807a544f7930b6aed1e6c11a143bb563b0339d97cdac4ba7243e46866c22f4b713028f1ec42bf71b1188854805578cc35a3d6d38d128f8ffb70e6c2b687a1b0641e72241c1f8d40cf357c0c99ad1b87dcee3ac943275b054df7ff280fcb29d10d8a4c92b12beb4b3a80abc8d1f6962471943ee612bc087aae5af46d05a99736e7fafd565af53bf2",
    "cx_p_token": "180b6c4aef1786bba0cc06e0a9deee65",
    "p_auth_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1aWQiOiIzNjEzMTY5MDQiLCJsb2dpblRpbWUiOjE3NzQ1MzIwNTY5MjksImV4cCI6MTc3NTEzNjg1Nn0.XWF99aNj5fua6ljeTowfvFftaXH9s7Vjs4CPE4fhTv4",
    "DSSTASH_LOG": "C_38-UN_1063-US_361316904-T_1774532056929",
    "spaceFid": "2401",
    "spaceRoleId": "\"\"",
    "tl": "1",
    "route": "9d49eb8197fe97fa5c58ae324c63daec",
    "JSESSIONID": "A4DA308B5823036C0634F4E9D62234AB",
    "route_mobilelearn": "9f35cde4c05eb4cb92f5442f645c02b6",
    "route_widget": "bab3250ca2ac0debca9ace8c65956cfa"
}

url_chazhao = "https://mobilelearn.xuexitong.com/v2/apis/active/student/activelist"
url_qiang = "https://mobilelearn.xuexitong.com/v2/apis/answer/stuAnswer"
url_qiang_person = "https://mobilelearn.chaoxing.com/v2/apis/answer/getAnswerAttendInfo"

params_chazhao = {
    "fid": "0",
    "courseId": courseId,
    "classId": classId,
}

# while True: #死循环
#     try:
#         # 1. 查活动（超快请求）
#         response_chazhao = session.get(
#             url_chazhao,
#             headers=headers_chazhao,
#             cookies=cookies_chazhao,
#             params=params_chazhao,
#             timeout=1  # 最重要：1秒超时，不卡死
#         )
#
#         data = response_chazhao.json()
#         activeList = data.get('data', {}).get('activeList', [])
#
#         # 2. 快速遍历 + 一找到就抢，不墨迹
#         for item in activeList:
#             t = item.get("type")
#             s = item.get("status")
#
#             if t == 4 and s == 1:
#                 activeId = item.get('id')
#                 if activeId:
#                     print("✅ 找到ID：", activeId)
#                     #是否有第一名
#                     params_qiang_person = {
#                         "classId": classId,
#                         "courseId": courseId,
#                         "activeId": activeId,
#                         "role": "0"
#                     }
#                     response_qiang = session.get(
#                         url_qiang_person,
#                         headers=headers_chazhao,
#                         cookies=cookies_chazhao,
#                         params=params_qiang_person,
#                         timeout=1  # 不卡顿
#                     )
#                     data_person = response_qiang.json()
#
#                     if(data_person.get('data', {}).get('attendList')!= []):
#                         print("已找到第一人,开始抢答")
#
#                         # 3. 立刻抢答（不等待、不延迟）
#                         params_qiang = {
#                             "classId": classId,
#                             "courseId": courseId,
#                             "activeId": activeId,
#                             "enterAnswer": ""
#                         }
#
#                         # 极速抢答请求
#                         response_qiang = session.get(
#                             url_qiang,
#                             headers=headers_chazhao,
#                             cookies=cookies_chazhao,
#                             params=params_qiang,
#                             timeout=1  # 不卡顿
#                         )
#
#                         print("🚀 抢答成功！")
#                         break  # 找到第一个就退出,bug:如果场上有两个抢答就有可能一直锁第二个导致抢答出问题 后期再改懒得弄了
#                     print("未找到第一人")
#
#         sleep(0.2)  #防止请求过快被拉闸
#
#     except Exception as e:
#         pass

import time

# 初始化状态：是否已经锁定了活动ID
found_active = False
locked_id = None

print("开始监控活动...")

while True:
    try:
        # 如果还没找到 ID，执行查活动逻辑
        if not found_active:
            response_chazhao = session.get(
                url_chazhao,
                headers=headers_chazhao,
                cookies=cookies_chazhao,
                params=params_chazhao,
                timeout=1
            )
            data = response_chazhao.json()
            activeList = data.get('data', {}).get('activeList', [])

            for item in activeList:
                if item.get("type") == 4 and item.get("status") == 1:
                    locked_id = item.get('id')
                    if locked_id:
                        print(f"✅ 已锁定活动ID：{locked_id}，停止扫描列表，进入抢答监听模式")
                        found_active = True
                        break  # 跳出 for 循环

            if not found_active:
                time.sleep(0.5)  # 没活动时稍微歇歇，防止频率过高被封
                continue  # 回到 while 开头继续查

        # -------------------------------------------------------
        # 一旦锁定 ID，以下逻辑将高频循环，不再请求 url_chazhao
        # -------------------------------------------------------

        params_qiang_person = {
            "classId": classId,
            "courseId": courseId,
            "activeId": locked_id,
            "role": "0"
        }

        response_qiang = session.get(
            url_qiang_person,
            headers=headers_chazhao,
            cookies=cookies_chazhao,
            params=params_qiang_person,
            timeout=1
        )
        data_person = response_qiang.json()

        # 检查是否有人开始抢答
        if data_person.get('data', {}).get('attendList'):
            print("🔥 检测到第一人出现，立即执行抢答！")

            params_qiang = {
                "classId": classId,
                "courseId": courseId,
                "activeId": locked_id,
                "enterAnswer": ""
            }

            # 极速抢答请求
            session.get(
                url_qiang,
                headers=headers_chazhao,
                cookies=cookies_chazhao,
                params=params_qiang,
                timeout=1
            )

            print("🚀 抢答指令已发出！")
            # 抢答完后，根据需求决定是直接退出(break)还是重置状态寻找下一个(found_active=False)
            # break
            found_active = False  # 如果一场可能有多个，重置状态回顶部重新扫描
            time.sleep(2)  # 抢完歇两秒，防止重复触发
        else:
            # print("等待第一人...") # 调试用，实际运行建议注释掉以提高速度
            time.sleep(0.01)  # 锁定ID后的监听频率，可以设短一点

    except Exception as e:
        # print(f"错误: {e}")
        time.sleep(0.5)  # 出错歇半秒
        pass