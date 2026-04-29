const sm = require("sm-crypto").sm2;
const plaintext = "123456";
//  生成测试密钥对
const keypair = sm.generateKeyPairHex();
const publicKey = keypair.publicKey;
const privateKey = keypair.privateKey;
//  加密
const encryptText = sm.doEncrypt(plaintext,publicKey);
console.log("密文：",encryptText);
//  解密
const decryptedText = sm.doDecrypt(encryptText,privateKey);
console.log("解密明文：",decryptedText);
