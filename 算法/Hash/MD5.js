const Crypto = require('crypto-js');

function MD5(txt){
    return Crypto.MD5(txt).toString()
};

console.log(MD5("123456"))