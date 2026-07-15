#测试文件不需要import，直接在参数里写上Fixture

class TestWeatherAPI:

    def test_weather_success(self,api_session01,weather_data):
        """测试成功获取天气数据"""
        url = "https://api.open-meteo.com/v1/forecast"
        params = {
            "latitude":weather_data["lat"],
            "longitude":weather_data["lon"],
            "current_weather":True
        }

        #使用全局会话发起请求
        response = api_session01.get(url,params=params)

        #断言响应状态码
        assert response.status_code == 200,f"{weather_data["city"]}接口请求失败"

        #断言返回的数据结构
        data = response.json()
        assert "current_weather" in data,"返回数据缺少current_weather字段"
        assert data["current_weather"]["temperature"] is not None,"温度数据为空"


    def test_invalid_coordinates(self,api_session01):
        """测试无效经纬度点处理（边界测试）"""
        url = "http://api.open-meteo.com/v1/forecast"
        params = {"latitude": 999, "longitude": 999, "current_weather": True}

        response = api_session01.get(url,params=params)
        #无效坐标返回400错误
        assert response.status_code == 400
#需要复习