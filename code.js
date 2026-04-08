m = function(t) {
                if (!t)
                    return h;
                if (void 0 !== t.allowEmptyArrays && "boolean" != typeof t.allowEmptyArrays)
                    throw new TypeError("`allowEmptyArrays` option can only be `true` or `false`, when provided");
                if (void 0 !== t.encodeDotInKeys && "boolean" != typeof t.encodeDotInKeys)
                    throw new TypeError("`encodeDotInKeys` option can only be `true` or `false`, when provided");
                if (null !== t.encoder && void 0 !== t.encoder && "function" != typeof t.encoder)
                    throw new TypeError("Encoder has to be a function.");
                var e = t.charset || h.charset;
                if (void 0 !== t.charset && "utf-8" !== t.charset && "iso-8859-1" !== t.charset)
                    throw new TypeError("The charset option must be either utf-8, iso-8859-1, or undefined");
                var n = a.default;
                if (void 0 !== t.format) {
                    if (!s.call(a.formatters, t.format))
                        throw new TypeError("Unknown format option provided.");
                    n = t.format
                }
                var r, o = a.formatters[n], i = h.filter;
                if (("function" == typeof t.filter || f(t.filter)) && (i = t.filter),
                r = t.arrayFormat in u ? t.arrayFormat : "indices"in t ? t.indices ? "indices" : "repeat" : h.arrayFormat,
                "commaRoundTrip"in t && "boolean" != typeof t.commaRoundTrip)
                    throw new TypeError("`commaRoundTrip` must be a boolean, or absent");
                var l = void 0 === t.allowDots ? !0 === t.encodeDotInKeys || h.allowDots : !!t.allowDots;
                return {
                    addQueryPrefix: "boolean" == typeof t.addQueryPrefix ? t.addQueryPrefix : h.addQueryPrefix,
                    allowDots: l,
                    allowEmptyArrays: "boolean" == typeof t.allowEmptyArrays ? !!t.allowEmptyArrays : h.allowEmptyArrays,
                    arrayFormat: r,
                    charset: e,
                    charsetSentinel: "boolean" == typeof t.charsetSentinel ? t.charsetSentinel : h.charsetSentinel,
                    commaRoundTrip: !!t.commaRoundTrip,
                    delimiter: void 0 === t.delimiter ? h.delimiter : t.delimiter,
                    encode: "boolean" == typeof t.encode ? t.encode : h.encode,
                    encodeDotInKeys: "boolean" == typeof t.encodeDotInKeys ? t.encodeDotInKeys : h.encodeDotInKeys,
                    encoder: "function" == typeof t.encoder ? t.encoder : h.encoder,
                    encodeValuesOnly: "boolean" == typeof t.encodeValuesOnly ? t.encodeValuesOnly : h.encodeValuesOnly,
                    filter: i,
                    format: n,
                    formatter: o,
                    serializeDate: "function" == typeof t.serializeDate ? t.serializeDate : h.serializeDate,
                    skipNulls: "boolean" == typeof t.skipNulls ? t.skipNulls : h.skipNulls,
                    sort: "function" == typeof t.sort ? t.sort : null,
                    strictNullHandling: "boolean" == typeof t.strictNullHandling ? t.strictNullHandling : h.strictNullHandling
                }}
function stringify(t, n) {
                var r, i = t, a = m(n);
                "function" == typeof a.filter ? i = (0,
                a.filter)("", i) : f(a.filter) && (r = a.filter);
                var s = [];
                if ("object" !== (0,
                e.default)(i) || null === i)
                    return "";
                var l = u[a.arrayFormat]
                  , p = "comma" === l && a.commaRoundTrip;
                r || (r = Object.keys(i)),
                a.sort && r.sort(a.sort);
                for (var d = o(), h = 0; h < r.length; ++h) {
                    var v = r[h]
                      , y = i[v];
                    a.skipNulls && null === y || c(s, g(y, v, l, p, a.allowEmptyArrays, a.strictNullHandling, a.skipNulls, a.encodeDotInKeys, a.encode ? a.encoder : null, a.filter, a.sort, a.allowDots, a.serializeDate, a.format, a.formatter, a.encodeValuesOnly, a.charset, d))
                }
                var b = s.join(a.delimiter)
                  , _ = !0 === a.addQueryPrefix ? "?" : "";
                return a.charsetSentinel && ("iso-8859-1" === a.charset ? _ += "utf8=%26%2310003%3B&" : _ += "utf8=%E2%9C%93&"),
                b.length > 0 ? _ + b : ""
            }
function defaul(e){
                var t = e.url.replace(e.baseURL, "")
                  , n = stringify(e.params || {});
                n && (t += (-1 === t.indexOf("?") ? "?" : a.default.options.delimiter || "&") + n),
                t = t.toLowerCase();
                var i = (0,
                o.default)(t, e.data)
                  , u = (0,
                r.default)(t, e.data, (0,
                s.default)());
                e.headers[i] = u
            }
e={
    "url": "/api/search/searchMulti",
    "method": "post",
    "data": {
        "searchKey": "郑州",
        "pageIndex": 2,
        "pageSize": 20,
        "filter": "{\"d\":[{\"start\":\"20241229\",\"end\":\"\",\"value\":\"0-0.25\"}]}"
    },
    "headers": {
        "common": {
            "Accept": "application/json, text/plain, */*"
        },
        "delete": {},
        "get": {},
        "head": {},
        "post": {
            "Content-Type": "application/x-www-form-urlencoded"
        },
        "put": {
            "Content-Type": "application/x-www-form-urlencoded"
        },
        "patch": {
            "Content-Type": "application/x-www-form-urlencoded"
        },
        "X-Requested-With": "XMLHttpRequest",
        "x-pid": "8e2b6ed88d4ee49a988f8a05e83f34d4"
    },
    "baseURL": "https://www.qcc.com",
    "transformRequest": [
        null
    ],
    "transformResponse": [
        null
    ],
    "timeout": 0,
    "xsrfCookieName": "XSRF-TOKEN",
    "xsrfHeaderName": "X-XSRF-TOKEN",
    "maxContentLength": -1,
    "maxBodyLength": -1,
    "transitional": {
        "silentJSONParsing": true,
        "forcedJSONParsing": true,
        "clarifyTimeoutError": false
    },
    "withCredentials": true
}
console.log( defaul(e))