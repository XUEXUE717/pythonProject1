import requests
url ="https://restapi.amap.com/v3/weather/weatherInfo"
params = {'key':'94b307c675364698e95bdabc2bf45280','city':'石柱土家族自治县','base':'1'}
response = requests.get(url,params=params)
data = response.json()
print(data)
assert response.status_code == 200,f"连接错误{response.status_code}"

assert data['status'] == '1',f"API调用失败，返回信息{data.get('info')}"

assert data['lives'][0]["city"] == "石柱土家族自治县"