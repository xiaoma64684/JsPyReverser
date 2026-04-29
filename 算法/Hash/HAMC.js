const crypto = require('crypto-js');

const message = '/api/home/getnewsflash?firstrankindex=&lastrankindex=1773301080728&lastranktime=1773301080728&pagesize=10{}';
const secret = 'iLAgiQ6rliBl4vl8kkiLkQBkgNk4NLvigvWlWl1iLk4NLvigvWlWlrkk66iri4ikv41iLk4NLvi4grllrkk66iri4ikv41ALBlkgkllriiLAgiQ6rliBl4vl8kkiLkQBkgNk4NLvigvWlWl1iLk4NLvigvWlWlrkk66iri4ikv41iLk4NLvi4grllrkk66iri4ikv41ALBlkgkllri';

const hmac = crypto.HmacSHA512(message,secret).toString()

console.log(hmac.substr(8, 20));


