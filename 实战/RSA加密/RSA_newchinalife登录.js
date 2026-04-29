/**
 * https://tms.newchinalife.com/ex//app/login/login.jsp
 * 一个登录参数RSA加密练习
 */
const JSEncrypt = require("jsencrypt");

var encrypt = new JSEncrypt();
var PUBLICKEY="-----BEGIN PUBLIC KEY-----"
+"MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAqCvtrtBBeP/LIO6VtFAUItx9Dwi9lXRX"
+"sSHT8C9p/yQ9FaUjB8YQTI7FL/HxggTU+P61A3a17GK23Whm4VNkriIDJZVd7opqnGzGC0XAdeml"
+"LCxmutZIypbUEhQmd68pZ+74e6QH2lu/lcukFFSdeI6p5IaWAUgvOjzPGUCZLKuABfhw8LoOmcFW"
+"LgPMQy6BZheKBqiLvFTx5eX9VbzaPCfZsSCxPRXb4snL5QyIbtBppamPW5TkUcGPECMNdbpfbIoX"
+"LBGhcxqrYEGNtXEwu47eOUBLbPPrE0o5KZ7sw3b1LepoxH3MXKpDHcBg1n3jUreE5ZfcNLX1GWKs"
+"eyNQiQIDAQAB"
+"-----END PUBLIC KEY-----";
var password = "123456"
function encryptMessage(message,publicKey){
    encrypt.setPublicKey(publicKey);    //转公钥对象
    var encrypted = encrypt.encrypt(message);   //加密
    return encrypted;
}
console.log("j_password:",encryptMessage(password,PUBLICKEY))