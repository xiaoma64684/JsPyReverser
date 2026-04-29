const CryptoJs = require('crypto-js');


encrypted=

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