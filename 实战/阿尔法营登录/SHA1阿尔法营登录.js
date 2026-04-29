/*
  https://aerfaying.com/
  登录接口SHA1加密
*/
const Crypto = require('crypto-js');

username = "142424242"
password = 'qwertyuio'

n = '/WebApi/Users/Login'
w = `username=${username}&password=${password}`
t = 'backdrop'
b = {
    "username": `${username}`,
    "password": `${password}`,
    "t": '',
    "s":''
}
if (void 0 !== w) {
                var x = 'DUE$DEHFYE(YRUEHD*&'
                  , k = c(n + "?" + w + x);
                (b = b || {}).t = k.t,
                b.s = k.s
            }

console.log(b)

function c (e, t) {
        var n = (new Date).getTime() + 2592e6 + (t || 3e4)
//        var n = 1775633786467
          , r = (e || "") + "&t=" + n;
        return {
            t: n,
            s: Crypto.SHA1(r).toString()
        }
    }