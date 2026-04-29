var pwd  = "123456";
var loginPBK = "MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQComqoAyvbCqO1EGsADwfNTWFQIUbm8CLdeb9TgjGLcz95mAo204SqTYdSEUxFsOnPfROOTxhkhfjbRxBV4/xjS06Y+kkUdiMGFtABIxRQHQIh0LrVvEZQs4NrixxcPI+b1bpE0gO/GAFSNWm9ejhZGj7UnqiHphnSJAVQNz2lgowIDAQAB";
const JSEncrypt = require("jsencrypt");
            try {
                var encrypt = new JSEncrypt();
                encrypt.setPublicKey(loginPBK);
                var pwd2 = encrypt.encrypt(pwd);
                pwd = "";
            } catch (exception) {
                pwd2 = "";
            }
console.log(pwd2)


// param = {
//             jsonViewType:true,
//             username : username,
//             password : pwd,
//             password2 : pwd2,
//             loginTheme:"b2c",
//             service:"https://loginst.suning.com//auth?targetUrl=https%3A%2F%2Fwww.suning.com%2F",
//             //oauth_redirect:"",
//             //trust_redirect:"",
//             rememberMe: rememberMeVal,
//             client : "app",
//             sceneId: "logonImg",
//             detect:getDetect(),
//             dfpToken:getDfpToken(),
//             terminal:getTerminal(),
//             loginChannel:getChannel()
//         }

