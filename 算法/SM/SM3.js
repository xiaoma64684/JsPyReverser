const sm3 = require('sm-crypto').sm3;
var data = "123456";
var res = sm3(data);

console.log(res)
console.log(res.length)