const Crypto = require('crypto-js');
var r = '123456'
n = {
    nonce:'O5iodZIo',
    servertime:1773476662,
    encode:function (t){
        return Crypto.SHA1(t).toString();
    }

}
var password = n.encode("" + n.encode(n.encode(r) + n.servertime) + n.nonce);
console.log(password)