const o = require('crypto-js');
var h = {
    parse: function(str) {
        // 使用 CryptoJS 的 enc.Utf8.parse 来转换
        return o.enc.Utf8.parse(str);
    }
};
var data = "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"
var i_v= "rekjdlareivdlk"
var i_vv = "gfslibvjklrnvfdkw"
var i_default = {
    a: "bvroqevdjqibsdkq",
    b: "eveqocftukbotqjcequcnkrqlw1oi"
}
function iv1() {
                var e = i_v
                  , n = i_vv;
                return e.substr(17, 2) + n.substr(34, 5) + i_default.a.substr(0, 1) + iv2()
            }
function iv2() {
                var e = i_v
                  , n = i_vv;
                return e.substr(17, 2) + n.substr(34, 5) + i_default.a.substr(1, 6) + iv3()
            }
function iv3() {
                var e = i_v
                  , n = i_vv;
                return e.substr(41, 4) + n.substr(52, 2) + i_default.a.substr(7, 2) + iv4()
            }
function iv4() {
                var e = i_v
                  , n = i_vv;
                return e.substr(32, 8) + n.substr(41, 5) + i_default.a.substr(9, 2) + iv5()
            }
function iv5() {
                var e = i_v
                  , n = i_vv;
                return e.substr(58, 16) + n.substr(68, 9) + i_default.a.substr(11, 5)
            }
e1 = function() {
                var e = i_v
                  , n = i_vv;
                return (e + n + "eveqocftukbotqjcequcnkrqlw1oi").replace("rek", "").replace("jdlareivdlkgfslibvjklrnvfdkw", "")
            }
B = function(t) {
                            return h.parse(unescape(encodeURIComponent(t)))
                        }
o2 = function(e) {
                return B(e + "1")
            }
r = function(n, i, r) {
                                    return t(i).decrypt({keySize:8}, n, i, r)
                                }
o1 = function(e, n, t) {
    return n = o2(n + "ll"),
        t.iv = o2(t.iv + "ll"),
        r(e, n, t)
}


function dec(e) {
                    var n = {
                        iv: iv1(),
                        mode: o.mode.CBC,
                        padding: o.pad.Pkcs7
                    }
                      , t = e1()
                      , a = JSON.parse(o.AES.decrypt(e, t, n).toString(o.enc.Utf8));
                    return a

            }
console.log(dec(data));