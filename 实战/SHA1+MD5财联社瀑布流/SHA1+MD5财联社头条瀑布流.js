const Crypto = require('crypto-js');

var lastTime = Math.floor(Date.now()/1000);
var t = 'app=CailianpressWeb&hasFirstVipArticle=1&lastTime='+lastTime+'&os=web&rn=20&subscribedColumnIds=&sv=8.4.6';
var sign = Crypto.MD5(Crypto.SHA1(t).toString()).toString();

function sg(){
    return sign
}
function lt(){
    return lastTime
}
sg();

