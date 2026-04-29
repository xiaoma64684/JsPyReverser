var pwd = "123456";

const Crypto = require('crypto-js');

function md5(txt){
    return Crypto.MD5(txt).toString()
};

console.log(md5("123456"))