const forge = require("node-forge");
//  使用公钥进行加密
/**
 *
 * @param {string} message 要加密的数据
 * @param {string} publicKeyPem  公钥pem字符串
 * @returns {string} bese64格式的RSA加密结果
 */
function encryptMessage(message,publicKeyPem){
    const publicKey = forge.pki.publicKeyFromPem(publicKeyPem); //字符串转Forge公钥对象
    const encrypted = publicKey.encrypt(message,'RSA-OAEP');  //指定填充模式公钥加密
    const encryptedBase64 = forge.util.encode64(encrypted); //二进制字符串转换为Base64
    return encryptedBase64;
}

//  使用私钥进行解密
function decryptMessage(encryptedBase64,privateKeyPem){
    const privateKey = forge.pki.privateKeyFromPem(privateKeyPem);  //字符串转Forge私钥对象
    const encrypted = forge.util.decode64(encryptedBase64); //Base64转换为二进制字符串
    const decrypted = privateKey.decrypt(encrypted,'RSA-OAEP'); //指定填充模式私钥解密
    return decrypted;
}

const publicKeyPem = '-----BEGIN RSA PUBLIC KEY-----\n' +
    'MEgCQQCtT5tSP11AZ7rR1XidUcqnLYf57XRNBu3RfYh/zHdx66tbPvv5JnLxo0Ls\n' +
    'hYNcuhEh/Ai3ubrQP9iaKkUuj3XRAgMBAAE=\n' +
    '-----END RSA PUBLIC KEY-----';
const privateKeyPem = '-----BEGIN RSA PRIVATE KEY-----\n' +
    'MIIBPAIBAAJBAK1Pm1I/XUBnutHVeJ1Ryqcth/ntdE0G7dF9iH/Md3Hrq1s++/km\n' +
    'cvGjQuyFg1y6ESH8CLe5utA/2JoqRS6PddECAwEAAQJAQSF6mIUxkUOqRLM5ub2E\n' +
    'MCF/SWCAZXYmJ6VKh+SaOtgcyjqIaadI/a1ee65/4pq2M0akmObXk854X1ge2E02\n' +
    'MQIhANop2cgCRkLAZ6fObRkbyI41XODZOv4j0rOsDseCp6PFAiEAy15eLiGZaDe8\n' +
    'Y5dIOQPZpfP7go2k3lgbkX1VxP4STp0CIQDD0Ryw8ZmvAJQJgrdZ+h4hxrP+/fx9\n' +
    'cBoHO0Bow1VFIQIhALWB2BTcMArwE9ffIbqhURPomkV/HfLEOHa1omNbUAORAiEA\n' +
    'zyeQlq5M2KkHLVA1PP4NHBNHxrCO72axl9/FVEn1hHw=\n' +
    '-----END RSA PRIVATE KEY-----';

const message = "Hello";
const encrypted = encryptMessage(message,publicKeyPem);
console.log("密文：",encrypted);
const decrypted = decryptMessage(encrypted,privateKeyPem);
console.log("明文：",decrypted);
