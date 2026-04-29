const Crypto = require('crypto-js');

function SHA(txt){
    console.log(Crypto.SHA1(txt).toString())
    console.log(Crypto.SHA224(txt).toString())
    console.log(Crypto.SHA3(txt).toString())
    console.log(Crypto.SHA512(txt).toString())
    console.log(Crypto.MD5(txt).toString())
};

SHA("275490adc943adeebbdeeb823289b0a4e29734d2");