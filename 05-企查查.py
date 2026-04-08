# -*- coding: utf-8 -*-
import random
import re
import time

import requests
import execjs
from cities import cities
from urllib.parse import urlencode
import urllib.parse

pid=''
class Qcc():
    def __init__(self):
        self.headers = {
            "authority": "www.qcc.com",
            "accept": "application/json, text/plain, */*",
            "accept-language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
            "cache-control": "no-cache",
            "content-type": "application/json",
            # "d4a47fe8c28bcc2588cc": "883927c081293f8a15f3b90343a1d51c1f2d6e7deb3e5547b2264e4e2a48a58866db723d8095dae737b18d2fb702396d434ca5110559387b45c27aa27c4b446f",
            "origin": "https://www.qcc.com",
            "pragma": "no-cache",
            "referer": "https://www.qcc.com/web/search?key=^%^E4^%^B8^%^87^%^E8^%^BE^%^BE^%^E9^%^9B^%^86^%^E5^%^9B^%^A2&p=2",
            "sec-ch-ua": "^\\^Not_A",
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": "^\\^Windows^^",
            "sec-fetch-dest": "empty",
            "sec-fetch-mode": "cors",
            "sec-fetch-site": "same-origin",
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0",
            # "x-pid": "e94f2de17629b575382a5510b779ec9f",
            "x-requested-with": "XMLHttpRequest",
        }

        self.url = 'https://www.qcc.com/api/search/searchMulti'
        self.js = execjs.compile(open(
            './04-企查查.js', encoding='utf-8').read())

    def get_data(self,retries=3):
        global  pid
        cookies = {
            # "acw_tc": "1a0c384e17432240949095288e00df59435c44c2fc3229b16b4db36e0d2085",
            "QCCSESSID": "2684b98369e48087f760b6c4f7",
            # "qcc_did": "5eac70a6-d5c9-41e3-96d9-90e48bc23b73",
            # "UM_distinctid": "195e040e1f39e9-0ae47b5c2fbc0a-4c657b58-190140-195e040e1f413ce",
            # "CNZZDATA1254842228": "1981911162-1743224103-https%253A%252F%252Fcn.bing.com%252F%7C1743224151"
        }
        # cookies = {
        #     "QCCSESSID": "2684b98369e48087f760b6c4f7",
        #     "qcc_did": "5eac70a6-d5c9-41e3-96d9-90e48bc23b73",
        #     "UM_distinctid": "195e040e1f39e9-0ae47b5c2fbc0a-4c657b58-190140-195e040e1f413ce",
        #     "acw_tc": "1a0c380b17434170164497439e010973cb941866784299460978a5ab4b07bd",
        #     "tfstk": "gGuSMt_HBTX70lBmZLd4GxyiWeaCFvTNd6NKsXQP9zURp9hT37uyEXeIdxycU0-nLv6IUxkQxQ2UpJME90R27FloZy4KRd8w7-UPoAu7p9zLrr3GCUXW7FlowkJ8jyYZzLMBI8eLJuELDre0TaI-paQvGWFFeMQ-pjdbn7wLwJeLkSFU_yeKpydjM-VKNcTbgBySNQele6dl2nl7hwQKlSp3Bbw_iS0bNuwTD-_dNqN7VRh-z8uO_S3qllrVTLaxsmk8GPT5I7ix1zFI-CIQdkgulWHWS1wxPXgbqm5N5jZQFm38c6QKwye8bDMWFg2-4xZgMoCBSSkaHb0-cBXxwAy7ySE2WCGYvmuuj4JAPPniazoKBKSzecNd4n7aC7dOAsZGRSwwGIshxTJ14juhs3Nu2SVVQIOfFrE8iSwyGIshxuF0gcdXGG85.",
        #     "CNZZDATA1254842228": "1981911162-1743224103-https%253A%252F%252Fcn.bing.com%252F%7C"+str(math.floor(time.time()))
        # }

        for c in cities:
            # print(c)
            url = "https://www.qcc.com/web/search"
            params = {
                "key": "郑州",
                "p": "2",
                "filter": "{\"d\":[{\"value\":\"0-0.25\"}]}"
            }
            response = requests.get(url, headers=self.headers, cookies=cookies, params=params)
            pattern = r"window\.pid='([a-f0-9]+)'"
            match = re.search(pattern, response.text)
            if match:
                pid = match.group(1)

                for i in range(1, 3):
                    e = {
                        "searchKey": c.replace("市", "") .replace("县",""),
                        "pageIndex": i,
                        "pageSize": 20,
                        "filter": "{\"d\":[{\"start\":\"20241229\",\"end\":\"\",\"value\":\"0-0.25\"}]}"
                    }
                    encoded_city = urllib.parse.quote(c.replace("市", "").replace("县", ""))
                    self.headers['referer'] = f'https://www.qcc.com/web/search?key={encoded_city}&p={random.randint(1, 3)}&filter=%7B%22d%22%3A%5B%7B%22value%22%3A%220-0.25%22%7D%5D%7D'
                    he = self.js.call('get_data', e)
                    self.headers[he['key']] = he['val']
                    self.headers['x-pid']=pid

                    res = requests.post(self.url, headers=self.headers,  cookies=cookies, json=e)

                    print(res.json())


                    time.sleep(.3)





if __name__ == '__main__':
    qcc = Qcc()
    # refresh_proxy_pool()
    qcc.get_data()
