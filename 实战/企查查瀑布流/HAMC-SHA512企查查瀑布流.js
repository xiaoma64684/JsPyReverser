const crypto = require('crypto-js');


BBB02 = {n: 20,codes:{
    "0": "W",
    "1": "l",
    "2": "k",
    "3": "B",
    "4": "Q",
    "5": "g",
    "6": "f",
    "7": "i",
    "8": "i",
    "9": "r",
    "10": "v",
    "11": "6",
    "12": "A",
    "13": "K",
    "14": "N",
    "15": "k",
    "16": "4",
    "17": "L",
    "18": "1",
    "19": "8"
}}

function BBB01 () {
                for (var e = (arguments.length > 0 && void 0 !== arguments[0] ? arguments[0] : "/").toLowerCase(), t = e + e, n = "", i = 0; i < t.length; ++i) {
                    var o = t[i].charCodeAt() % BBB02.n;
                    n += BBB02.codes[o]
                }
                return n
            }


function AAA04(e, n) {
                                return crypto.HmacSHA512(e,n)
                            }

function AAA02(e, t) {
                return AAA04(e, t).toString()
            }

function AAA01() {
                var e = arguments.length > 1 && void 0 !== arguments[1] ? arguments[1] : {}
                  , t = (arguments.length > 0 && void 0 !== arguments[0] ? arguments[0] : "/").toLowerCase()
                  , n = JSON.stringify(e).toLowerCase();
                return AAA02(t + n, BBB01(t)).toLowerCase().substr(8, 20)
}
function CCC01 () {
                var e = arguments.length > 1 && void 0 !== arguments[1] ? arguments[1] : {}
                  , t = arguments.length > 2 && void 0 !== arguments[2] ? arguments[2] : ""
                  , n = (arguments.length > 0 && void 0 !== arguments[0] ? arguments[0] : "/").toLowerCase()
                  , i = JSON.stringify(e).toLowerCase();
                return (0,
                AAA02)(n + "pathString" + i + t, (0,
                BBB01)(n))
            }

function CCC02() {
                return '347cbdb8b47c9156ecb74aeabca1d72c'
            }

//外部调用
function jm(url){
    t = url;
    i = AAA01(t)
    u = CCC01(t, undefined, (0,
                CCC02)());
    return {[i]:u}
}