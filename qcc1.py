# -*- coding: utf-8 -*-
import random
import time

import requests
import execjs
from cities import cities
from urllib.parse import urlencode
import urllib.parse

from requests.exceptions import RequestException

# 代理服务API地址（示例）
PROXY_API = 'http://need1.syhttp.com/sygetip?apikey=7fccce80&pwd=a2e62e1a24dcaf1021882e5098693d89&getnum=5&geshi=2&fenge=1'

# 代理池
PROXY_POOL = []
CITY_INDEX = 0  # 当前城市索引
PROXY_INDEX = 0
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
            "x-pid": "e94f2de17629b575382a5510b779ec9f",
            "x-requested-with": "XMLHttpRequest",
        }

        self.url = 'https://www.qcc.com/api/search/searchMulti'
        self.js = execjs.compile(open(
            './04-企查查.js', encoding='utf-8').read())
        self.current_city_index = 0  # 当前处理的城市索引
        global PROXY_INDEX
        PROXY_INDEX = 0

    def get_data(self,):
            global CITY_INDEX, PROXY_INDEX
            cookies = {
                # "acw_tc": "1a0c384e17432240949095288e00df59435c44c2fc3229b16b4db36e0d2085",
                "QCCSESSID": "2684b98369e48087f760b6c4f7",
                # "qcc_did": "5eac70a6-d5c9-41e3-96d9-90e48bc23b73",
                # "UM_distinctid": "195e040e1f39e9-0ae47b5c2fbc0a-4c657b58-190140-195e040e1f413ce",
                # "CNZZDATA1254842228": "1981911162-1743224103-https%253A%252F%252Fcn.bing.com%252F%7C1743224151"
            }

            while CITY_INDEX < len(cities):
                city = cities[CITY_INDEX]
                # 每两页切换代理和城市
                for page in [1, 2]:  # 固定每个代理处理2页

                    if PROXY_INDEX >= len(PROXY_POOL):
                        print("代理池已用尽，刷新代理池...")
                        refresh_proxy_pool()
                        PROXY_INDEX = 0
                    proxy = PROXY_POOL[PROXY_INDEX]
                    proxies = {'http': proxy, 'https': proxy}
                    e = {
                        "searchKey": city.replace("市", "").replace("县", ""),
                        "pageIndex": page,
                        "pageSize": 20,
                        "filter": "{\"d\":[{\"start\":\"20241229\",\"end\":\"\",\"value\":\"0-0.25\"}]}"
                    }
                    encoded_city = urllib.parse.quote(city.replace("市", "").replace("县", ""))
                    self.headers[
                        'referer'] = f'https://www.qcc.com/web/search?key={encoded_city}&p={random.randint(1, 3)}&filter=%7B%22d%22%3A%5B%7B%22value%22%3A%220-0.25%22%7D%5D%7D'
                    he = self.js.call('get_data', e)
                    self.headers[he['key']] = he['val']
                    try:
                        print(f"城市: {city}, 页码: {page}, 使用代理: {proxy}")
                        res = requests.post(self.url, headers=self.headers, proxies=proxies, cookies=cookies, json=e)
                        print(res.json())
                        time.sleep(1)
                    except RequestException as e:
                        print(f"请求失败: {e}")

                PROXY_INDEX += 1
                CITY_INDEX += 1


                print("所有代理用完。")

def refresh_proxy_pool():
    """从代理服务API获取代理并更新代理池"""
    global PROXY_POOL
    try:
        response = requests.get(PROXY_API, timeout=10)
        if response.status_code == 200:
            proxies = response.json()['data']  # 假设API返回JSON格式的代理列表
            PROXY_POOL = [f"http://{proxy['ip']}:{proxy['port']}" for proxy in proxies]
            print(f"代理池已更新，当前代理数量：{len(PROXY_POOL)}")
        else:
            print(f"无法获取代理，状态码：{response.status_code}")
    except RequestException as e:
        print(f"获取代理失败：{e}")

def get_proxy(i):
    """从代理池中随机选择一个代理"""
    global PROXY_POOL
    if not PROXY_POOL:
        refresh_proxy_pool()
    return (PROXY_POOL)[i] if PROXY_POOL else None

if __name__ == '__main__':
    qcc = Qcc()
    refresh_proxy_pool()
    qcc.get_data()
