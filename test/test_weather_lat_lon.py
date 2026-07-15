import pytest
import requests
import yaml
import os
current_dir = os.path.dirname(os.path.abspath(__file__))#动态获取当前文件的相对位置
yaml_path = os.path.join(current_dir,'..','data','weather_data.yaml')
try:
    with open(yaml_path,'r',encoding='utf-8') as f:
        yaml_data = yaml.safe_load(f)
    data = yaml_data["weather_case"]
except FileNotFoundError:
    pytest.fail(f"致命错误，找不到文件，请检查文件路径是否正确:{yaml_path}")
except yaml.YAMLError as e:
    pytest.fail(f"文件格式不正确{e}")
except Exception as e:
    pytest.fail(f"致命错误：读取测试数据时发生未知异常：{e}")


url = "https://restapi.amap.com/v3/weather/weatherInfo"
@pytest.mark.parametrize("case",data)
def test_weather(case):
    city = case['city']
    #assert city != "","缺少城市名称"
    params = {"city": city, "key": "94b307c675364698e95bdabc2bf45280", "base":1}
    response = requests.get(url=url,params=params)
    data_weather = response.json()

    assert response.status_code == 200,f"状态码错误{response.status_code}"
    assert data_weather.get("status")=="1",f"status的值错误:{data_weather["status"]}"
    assert len(data_weather["lives"]) != 0,"lives为空"

