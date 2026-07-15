import requests
import json
url = "https://restapi.amap.com/v3/weather/weatherInfo"
city_data =[
    ("北京","110000","北京市"),
    ("上海","310000","上海市"),
    ("重庆","500000","重庆市")
]
class TestWeatherApi:
    def test_weatherapi(self,amap_session):
        params = {"city":"110000","extensions":"base"}
        response = amap_session.get(url,params=params)
        assert response.status_code == 200,f"连接错误{response.status_code}"
        data = response.json()
        assert data["status"] == "1"
        assert data["lives"] != []
        assert data["lives"][0]["city"] == "北京市"

    def test_amap_weather_invalid_key(self,amap_session):
        """测试使用无效key时点报错处理（负面测试）"""
        #临时覆盖掉正确点key
        amap_session.params["key"]="invalid_key_123"

        params = {"city":"110000","extensions":"base"}
        response = amap_session.get(url,params=params)


        data = response.json()
        assert data["status"] == '0'
        assert data["infocode"] == "10001"