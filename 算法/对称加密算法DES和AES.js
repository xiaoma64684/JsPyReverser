const CryptoJs = require('crypto-js');
var key = CryptoJs.enc.Utf8.parse('dsa213d'),
    Iv = CryptoJs.enc.Utf8.parse('dsads23d'),
    text = CryptoJs.enc.Utf8.parse('text');

encrypted = CryptoJs.DES.encrypt(text,key,
    {
        iv:Iv,
        mode:CryptoJs.mode.CBC,
        padding:CryptoJs.pad.Pkcs7
    }
).toString();


decrypted = CryptoJs.DES.decrypt(encrypted, key,
    {
        iv: Iv,
        mode: CryptoJs.mode.CBC,
        padding: CryptoJs.pad.Pkcs7
    }
).toString(CryptoJs.enc.Utf8);

console.log(encrypted);
console.log(decrypted);
// console.log(Key);
// console.log(Iv);
// console.log(text);