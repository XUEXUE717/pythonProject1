import pytest

url = "https://restapi.amap.com/v3/weather/weatherInfo"
city_data =[
    ("北京","110000","北京市"),
    ("上海","310000","上海市"),
    ("重庆","500000","重庆市")
]
class TestWeatherApi:
    #使用@pytest.mark.parametrize装饰测试方法
    #注意：如果写在类里，第一个参数必须是self
    @pytest.mark.parametrize(
        "city_name,city_code,expected_city",#参数名
        city_data,
        ids = ["测试北京","测试上海","测试广州"]#用自定义名称
    )
    def test_amap_weather_sucess(self,amap_session,city_name,city_code,expected_city):
        """
                测试成功获取多城市实时天气
                amap_session: 从 conftest.py 注入的公共会话
                city_name, city_code, expected_city: 从参数化列表动态传入的数据
                """

        params = {"city":city_code,"extensions":"base"}

        response = amap_session.get(url,params=params)
        assert response.status_code == 200,f"连接错误{response.status_code}"
        data = response.json()
        assert data["status"] == "1"
        assert data["lives"] != []
        assert data["lives"][0]["city"] == expected_city

    def test_amap_weather_invalid_key(self,amap_session):
        """测试使用无效key时点报错处理（负面测试）"""
        #临时覆盖掉正确点key
        amap_session.params["key"]="invalid_key_123"

        params = {"city":"110000","extensions":"base"}
        response = amap_session.get(url,params=params)


        data = response.json()
        assert data["status"] == '0'
        assert data["infocode"] == "10001"