const crypto = require('crypto');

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

function encryptMessage(message, publicKey) {
    const buffer = Buffer.from(message);
    const encrypted = crypto.publicEncrypt({
        key: publicKey,
        padding: crypto.constants.RSA_PKCS1_PADDING
    }, buffer);
    return encrypted.toString('base64');
}

function decryptMessage(encryptedMessage, privateKey) {
    const buffer = Buffer.from(encryptedMessage, 'base64');
    const decrypted = crypto.privateDecrypt({
        key: privateKey,
        padding: crypto.constants.RSA_PKCS1_PADDING
    }, buffer);
    return decrypted.toString();
}

// 测试
var data = 'Hello';
var encrypted = encryptMessage(data, publicKey);
console.log("密文：", encrypted);
var decrypted = decryptMessage(encrypted, privateKey);
console.log("明文：", decrypted);