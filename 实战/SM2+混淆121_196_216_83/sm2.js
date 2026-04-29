const sm = require("sm-crypto").sm2;
const plaintext = "123456";
const publicKey = '04f097212e63d49c0189c9df6c78903a7ff353ee5eb1563ac410777be22a4c2193e81c5b16c3048b36598057cd07b352754e9f613e8d2cf3e891eba5751e0d6f30';
            function _0x3045f0(plaintext, publicKey) {
                if (plaintext){
                    return '04' + sm.doEncrypt(plaintext + '', publicKey || '04f097212e63d49c0189c9df6c78903a7ff353ee5eb1563ac410777be22a4c2193e81c5b16c3048b36598057cd07b352754e9f613e8d2cf3e891eba5751e0d6f30', 0x1);
                }
                return null;
            }

console.log(_0x3045f0(plaintext,publicKey).length)
