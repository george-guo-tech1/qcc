# author：墨雨微晴
# date：2023/01/16
# note：企查查批量查询接口，可以获取多条企业信息，且速度较快
# note：需要填写自己的账号cookie，且最大的单次爬取数量取决于自己的账号等级，如vip为5000条，svip为10000条

import requests
import json
import re
import os
import hmac
import time
import hashlib
import datetime
import logging
import pandas as pd

# user_cookie
# 用户cookie，填写自己的用户cookie
cookie = {
    "qcc_did": "5eac70a6-d5c9-41e3-96d9-90e48bc23b73",
    "UM_distinctid": "195e040e1f39e9-0ae47b5c2fbc0a-4c657b58-190140-195e040e1f413ce",
    "QCCSESSID": "cacaa46ccbf91b438420f8ca99",
    "acw_tc": "1a0c39d117436754815404629e00400815c6eb94bf888ca34bf8c64991035c",
    "tfstk": "gj4xwkMNRTX0KouhoZskStw8MECo6PF4m-PBSADDf8e8OWJmfmXqBue_UmDXosoTe5wdgfX4SIrzKWT0oiuMWquZ59Xh-wc4gVu6wCgzjxP7af1oGRnUfeuZ59XoDyZFaVyExA9zf71-sfcs1RM6V4Mr6AG_CxiWFXhE5Aw_CYtSgjGXfETXP7Mr1VM_CV1-PbFHDA-ZCFECTkysTZpkWFU-MmH9SYLtqzTnDvMseF6QyjBsdSMJ5FMDbWSzwSXv8704SJh3naTYp5NUf0U9F9Hay7abf7JABqFu3y3bJtLmZ4kmAliRGZN-kxnTW0OM0qE_3Pn4DC5UNqwzYvof4Tl8oymtL0p5h7V-hDETnT8snkF7eD4kEe0QY8UtA2sy1y4Lx8Jnpfxfw_KwbmGyz_ZmSh3EEpl-K_VkbholAbHhw_KwbmGrwvfoKh-ZqM1..",
    "CNZZDATA1254842228": "1981911162-1743224103-https%253A%252F%252Fcn.bing.com%252F%7C1743663326"
}
cookies_str = "; ".join(f"{k}={v}" for k, v in cookie.items())
cookies_str = \
    "qcc_did=63d30c82-81f8-47b7-9fe3-8707f02676f3; UM_distinctid=196ba44cbad10e0-052b57f323df178-4c657b58-190140-196ba44cbae1018; acw_tc=0a47308e17520466158394535e005fc9edf39bae1a37d42c970180d362531c; QCCSESSID=ba00cbcf8494991bab7b4c7069; _c_WBKFRo=EbhxcOyYSoZ8TsDWYvnqFQhhuc7yd8jwPyoXRShi; _nb_ioWEgULi=; CNZZDATA1254842228=749582728-1752046620-https%253A%252F%252Fcn.bing.com%252F%7C1752048386"
def get_pid_tid():
    url = 'https://www.qcc.com/web/search/advance?hasState=true'

    headers = {

            "authority": "www.qcc.com",
            "accept": "application/json, text/plain, */*",
            "accept-language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
            "cache-control": "no-cache",
            "content-type": "application/json",
            'Cookie': cookies_str,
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

    res = requests.get(url, headers=headers,cookies=cookie).text
    try:
        pid = re.findall("pid='(.*?)'", res)[0]
        tid = re.findall("tid='(.*?)'", res)[0]
    except:
        pid = ''
        tid = ''

    return pid, tid

def seeds_generator(s):
    seeds = {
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
    seeds_n = 20

    if not s:
        s = "/"
    s = s.lower()
    s = s + s

    res = ''
    for i in s:
        res += seeds[str(ord(i) % seeds_n)]
    return res

def a_default(url: str = '/', data: object = {}):
    url = url.lower()
    dataJson = json.dumps(data, ensure_ascii=False, separators=(',', ':')).lower()

    hash = hmac.new(
        bytes(seeds_generator(url), encoding='utf-8'),
        bytes(url + dataJson, encoding='utf-8'),
        hashlib.sha512
    ).hexdigest()
    return hash.lower()[8:28]

def r_default(url: str = '/', data: object = {}, tid: str = ''):
    url = url.lower()
    dataJson = json.dumps(data, ensure_ascii=False, separators=(',', ':')).lower()

    payload = url + 'pathString' + dataJson + tid
    key = seeds_generator(url)

    hash = hmac.new(
        bytes(key, encoding='utf-8'),
        bytes(payload, encoding='utf-8'),
        hashlib.sha512
    ).hexdigest()
    return hash.lower()

def parse(text):
    datas = json.loads(text)['Result']
    for data in datas:
        try:
            print(data)
            data_dic = {}
            data_dic['KeyNo'] = data['KeyNo']                                   # keyno
            data_dic['Name'] = data['Name']                                     # 名称
            data_dic['CreditCode'] = data['CreditCode']                         # 统一社会信用代码
            data_dic['OperName'] = data['OperName']                             # 法定代表人
            data_dic['Status'] = data['Status']                                 # 经营状况
            data_dic['StartDate'] = datetime.datetime.fromtimestamp((int(data['StartDate'])/1000)).strftime('%Y-%m-%d')     # 成立日期
            data_dic['Address'] = data['Address']                               # 地址
            data_dic['RegistCapi'] = data['RegistCapi']                         # 注册资本
            data_dic['ContactNumber'] = data['ContactNumber']                   # 联系电话
            data_dic['Email'] = data['Email']                                   # email
            try:
                data_dic['tel'] = re.findall('"t":"(.*?)"', data['TelList'])[0] # 手机号码
            except:
                data_dic['tel'] = ''
            data_dic['CityCode'] = data['Area']['CityCode']                     # 城市代码
            data_dic['City'] = data['Area']['City']                             # 城市
            data_dic['CountyCode'] = data['Area']['CountyCode']                 # 区域代码
            data_dic['County'] = data['Area']['County']                         # 区域名
            data_dic['lat'] = data['X']                                         # 纬度
            data_dic['lng'] = data['Y']                                         # 经度

            datas = pd.DataFrame(data_dic, index=[0])
            logging.info(data_dic)
            file_path = 'qcc1.csv'
            if os.path.exists(file_path):
                datas.to_csv(file_path, mode='a', index=False, header=False, encoding='utf-8-sig')
            else:
                datas.to_csv(file_path, mode='w', index=False, header=True, encoding='utf-8-sig')
        except Exception as e:
            print(e)
            continue

def make_request(data, pid, tid):
    url = 'https://www.qcc.com/api/search/searchMulti'
    headers = {
        'accept': 'application/json, text/plain, */*'
        ,'accept-encoding': 'gzip, deflate, br'
        ,'accept-language': 'zh-CN,zh;q=0.9'
        ,'content-length': '141'
        ,'content-type': 'application/json'
        ,'cookie': cookies_str
        ,'origin': 'https://www.qcc.com'
        ,'referer': 'https://www.qcc.com/web/search/advance?hasState=true'
        ,'sec-fetch-dest': 'empty'
        ,'sec-fetch-mode': 'cors'
        ,'sec-fetch-site': 'same-origin'
        ,'user-agent': 'Mozilla/5.0 (Windows NT 6.3; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36'
        ,'x-requested-with': 'XMLHttpRequest'
    }

    headers['x-pid'] = pid

    req_url = '/api/search/searchmulti'

    key = a_default(req_url, data)
    val = r_default(req_url, data, tid)
    headers[key] = val

    res = requests.post(url=url, headers=headers, json=data).text
    parse(res)

from cities import  cities
if __name__ == '__main__':
    # 由于查询接口种类参数较为复杂，故不对接口数据作统一化处理，需要查询时通过F12进行统一接口调用
    # data = {"filter":"{\"r\":[{\"pr\":\"GD\",\"cc\":[440105]}],\"i\":[\"F\"],\"s\":[\"20\",\"10\",\"50\",\"60\",\"117\"],\"rc\":[{\"min\":\"0\",\"max\":\"500\"}],\"ct\":[\"10\"],\"c\":[\"CNY\"],\"d\":[{\"start\":\"20180112\",\"end\":\"20200112\"}]}","pageSize":20,"isAgg":"false","pageIndex":1,"isLimit":False}

    for c in cities:

        data = {
            "pageSize": 20,
            "filter": "{\"d\":[{\"start\":\"20250409\",\"end\":\"\",\"value\":\"0-0.25\"}]}"
        }
        if len(c) > 2:
            data["searchKey"]= c.replace("市", "").replace("县", "").replace("自治县", "")
        else:
            data["searchKey"]= c


        pid, tid = get_pid_tid()

        for i in range(1, 3):
                print('城市'+c+' 第'+str(i)+'页')
                data['pageIndex'] = i
                try:
                    make_request(data, pid, tid)
                except Exception as e:
                    print(e)
                time.sleep(2.4)
