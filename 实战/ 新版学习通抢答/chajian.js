// ==UserScript==
// @name         学习通自动抢答插件
// @namespace    http://tampermonkey.net/
// @version      1.0
// @description  将 Python 抢答脚本转为浏览器插件逻辑
// @author       Claude
// @match        *://mobilelearn.chaoxing.com/*
// @match        *://mobilelearn.xuexitong.com/*
// @grant        none
// ==/UserScript==

(function() {
    'use strict';

    const classId = '144560682';
    const courseId = '262662211';

    const url_chazhao = "https://mobilelearn.xuexitong.com/v2/apis/active/student/activelist";
    const url_qiang = "https://mobilelearn.xuexitong.com/v2/apis/answer/stuAnswer";
    const url_qiang_person = "https://mobilelearn.chaoxing.com/v2/apis/answer/getAnswerAttendInfo";

    let found_active = false;
    let locked_id = null;

    console.log("🚀 抢答调试版已启动...");

    async function request(url, params = {}) {
        const queryString = new URLSearchParams(params).toString();
        const fullUrl = queryString ? `${url}?${queryString}` : url;

        console.log("请求：", fullUrl);

        try {
            const res = await fetch(fullUrl, {
                credentials: 'include'
            });
            console.log("响应状态：", res.status);

            const text = await res.text();
            console.log("响应内容：", text);

            const data = JSON.parse(text);
            console.log("解析结果：", data);
            return data;
        } catch (e) {
            console.log("请求或解析失败：", e);
            return {};
        }
    }

    async function sleep(ms) {
        return new Promise(resolve => setTimeout(resolve, ms));
    }

    async function start() {
        while (true) {
            try {
                if (!found_active) {
                    console.log("开始查活动...");
                    const data = await request(url_chazhao, {
                        fid: 0,
                        courseId: courseId,
                        classId: classId
                    });

                    const activeList = data?.data?.activeList || [];
                    console.log("activeList数量：", activeList.length);

                    for (const item of activeList) {
                        // 类型4是抢答，状态1是进行中
                        if (item.type === 4 && item.status === 1) {
                            locked_id = item.id;
                            if (locked_id) {
                                console.log(`✅ 已锁定活动ID：${locked_id}，进入抢答监听模式`);
                                found_active = true;
                                break;
                            }
                        }
                    }

                    if (!found_active) {
                        await sleep(500);
                        continue;
                    }
                }

                console.log("开始查第一人...");
                const data_person = await request(url_qiang_person, {
                    classId: classId,
                    courseId: courseId,
                    activeId: locked_id,
                    role: 0
                });

                const attendList = data_person?.data?.attendList || [];

                if (attendList.length > 0) {
                    console.log("🔥 检测到第一人出现，立即执行抢答！");

                    const qiangResult = await request(url_qiang, {
                        classId: classId,
                        courseId: courseId,
                        activeId: locked_id,
                        enterAnswer: ""
                    });

                    console.log("抢答返回：", qiangResult);
                    console.log("🚀 抢答指令已发出！");
                    found_active = false;
                    await sleep(2000);
                } else {
                    await sleep(10);
                }
            } catch (e) {
                console.log("循环错误：", e);
                await sleep(500);
            }
        }
    }

    start();
})();
