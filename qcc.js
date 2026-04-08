hmac=function(e, n) {
                                return new p.HMAC.init(t,n).finalize(e)
                            }
_r=function(e, t) {
                return hmac(e, t).toString()
            }
_codes={
    "0": "W",
    "1": "l",
    "2": "k",
    "3": "B",
    "4": "Q",
    "5": "g",
    "6": "f",
    "7": "i",
    "8": "i",
    "9": "r",
    "10": "v",
    "11": "6",
    "12": "A",
    "13": "K",
    "14": "N",
    "15": "k",
    "16": "4",
    "17": "L",
    "18": "1",
    "19": "8"
}
r=function() {
                for (var e = (arguments.length > 0 && void 0 !== arguments[0] ? arguments[0] : "/").toLowerCase(), t = e + e, n = "", i = 0; i < t.length; ++i) {
                    var o = t[i].charCodeAt() % _codes.n;
                    n += _codes.codes[o]
                }
                return n
            }
s=function() {
                var e = arguments.length > 1 && void 0 !== arguments[1] ? arguments[1] : {}
                  , t = (arguments.length > 0 && void 0 !== arguments[0] ? arguments[0] : "/").toLowerCase()
                  , n = JSON.stringify(e).toLowerCase();
                return a.default(t + n, r(t)).toLowerCase().substr(8, 20)
            }
t="/api/search/searchmulti"
key=s(t,{
    "searchKey": "黑河",
    "pageIndex": 1,
    "pageSize": 20,
    "filter": "{\"d\":[{\"value\":\"0-0.25\",\"start\":\"20250410\"}]}"
})
console.log(key)