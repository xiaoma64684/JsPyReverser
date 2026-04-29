const fs = require('fs');

// 同步最简读取
const txt = fs.readFileSync('1.txt', 'utf8');


var d={
    a:require('crypto-js')
}
//var f = d.a.enc.Utf8.parse("jo8j9wGw%6HbxfFn"); 页面的假数据
var f = {
    "words": [
        1148467306,
        964118391,
        624314466,
        2019968622
    ],
    "sigBytes": 16
}
var m = d.a.enc.Utf8.parse("0123456789ABCDEF");


function b(t) {
            var e = d.a.enc.Hex.parse(t)
              , n = d.a.enc.Base64.stringify(e)
              , a = d.a.AES.decrypt(n, f, {
                iv: m,
                mode: d.a.mode.CBC,
                padding: d.a.pad.Pkcs7
            })
              , r = a.toString(d.a.enc.Utf8);
            return r.toString()
        }
function c(){
    fs.writeFileSync('1.txt',b(txt) );
    return (1);
}
console.log(c())




