/**
 * https://my.gench.edu.cn/FAP5.IdentityServer/SignIn2.html?ReturnUrl=%2FFAP5.IdentityServer%2Fconnect%2Fauthorize%2Fcallback%3Fscope%3Dopenid%2520profile%2520privacy%26redirect_uri%3Dhttps%253A%252F%252Fcas.gench.edu.cn%252Fcas%252Flogin%26client_id%3Db217bcc5-354f-4466-8891-e614452fded8%26response_type%3Dcode%26state%3D6858
 * 案例变化原先是RSA现在未知无法解决
 * **/
const js_base64 = require('js-base64');
console.log(js_base64.encode("123456"));
console.log(js_base64.encode("admin"));