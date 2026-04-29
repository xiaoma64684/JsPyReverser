/*
    这个库只是单独的SM4加密
    需要的参数：
        key 密钥会生成后面的加密解密的密钥轮 16字节
        mode    加密模式分为 ecb bcb
        cipherType  输出格式
        iv （在bcb模式才有）偏移量 16字节
 */
const SM4 = require('gm-crypt').sm4;

const sm4Config = {
    key: '1111111111111111',   // 必需：16字节密钥
    mode: 'bcb',               // 加密模式
    iv:'1111111111111111'  ,  //偏移量 16字节 bcb模式特有
    cipherType: 'base64'    // 输出base64格式

};

const sm4 = new SM4(sm4Config);

// 加密
const plainText = '1234567';
const encrypted = sm4.encrypt(plainText);
console.log('加密后:', encrypted);

// 解密
const decrypted = sm4.decrypt(encrypted);
console.log('解密后:', decrypted);