const sm4 = require('sm-crypto').sm4;

const key = '123456789abcde01123123456789abcd';
var data = '123456';
const encryptText = sm4.encrypt(data,key)
console.log("密文：",encryptText);
const decryptText = sm4.decrypt(encryptText,key)
console.log("解密明文：",decryptText);
