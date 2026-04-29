const JSEncrypt = require("jsencrypt");
var encrypt = new JSEncrypt();  //初始化JSEncrypt对象
const publicKey = '-----BEGIN RSA PUBLIC KEY-----\n' +
    'MEgCQQCtT5tSP11AZ7rR1XidUcqnLYf57XRNBu3RfYh/zHdx66tbPvv5JnLxo0Ls\n' +
    'hYNcuhEh/Ai3ubrQP9iaKkUuj3XRAgMBAAE=\n' +
    '-----END RSA PUBLIC KEY-----';
const privateKey = '-----BEGIN RSA PRIVATE KEY-----\n' +
    'MIIBPAIBAAJBAK1Pm1I/XUBnutHVeJ1Ryqcth/ntdE0G7dF9iH/Md3Hrq1s++/km\n' +
    'cvGjQuyFg1y6ESH8CLe5utA/2JoqRS6PddECAwEAAQJAQSF6mIUxkUOqRLM5ub2E\n' +
    'MCF/SWCAZXYmJ6VKh+SaOtgcyjqIaadI/a1ee65/4pq2M0akmObXk854X1ge2E02\n' +
    'MQIhANop2cgCRkLAZ6fObRkbyI41XODZOv4j0rOsDseCp6PFAiEAy15eLiGZaDe8\n' +
    'Y5dIOQPZpfP7go2k3lgbkX1VxP4STp0CIQDD0Ryw8ZmvAJQJgrdZ+h4hxrP+/fx9\n' +
    'cBoHO0Bow1VFIQIhALWB2BTcMArwE9ffIbqhURPomkV/HfLEOHa1omNbUAORAiEA\n' +
    'zyeQlq5M2KkHLVA1PP4NHBNHxrCO72axl9/FVEn1hHw=\n' +
    '-----END RSA PRIVATE KEY-----';
//公钥加密
/**
 *
 * @param {string} message 要加密的字符串
 * @param {string} publicKey 公钥
 * @returns {string} 返回密文
 */
function encryptMessage(message,publicKey){
    encrypt.setPublicKey(publicKey);    //转公钥对象
    var encrypted = encrypt.encrypt(message);   //加密
    return encrypted;
}
//私钥加密
function decryptMessage(message,privateKey){
    encrypt.setPrivateKey(privateKey);
    var decrypted = encrypt.decrypt(message);
    return decrypted;
}

//测试
var data = 'Hello';
var encrypted = encryptMessage(data,publicKey);
console.log("密文：",encrypted);
var decrypted = decryptMessage(encrypted,privateKey)
console.log("明文：",decrypted);