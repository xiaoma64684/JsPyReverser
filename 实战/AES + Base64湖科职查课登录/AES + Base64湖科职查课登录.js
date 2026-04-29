const CryptoJs = require('crypto-js');
const js_base64= require('js-base64');
password = "#Ma5556663132"
function encrypted(t) {
                var e = 'qzkj1kjghd=876&*'
                  , s = CryptoJs.enc.Utf8.parse(e);
                encrypted_str_base64 = CryptoJs.AES.encrypt('\"'+t+'\"', s, {
                    mode: CryptoJs.mode.ECB,
                    padding: CryptoJs.pad.Pkcs7
                }).toString();
                encrypted_str_base64X2 = js_base64.btoa(encrypted_str_base64);
    return encrypted_str_base64X2;
}

console.log(encrypted(password))