"""def test_get_weather(api_session):
    #pytest会自动找到connftest.py里点api_session并注入
    print(f"使用点基础URL是:{api_session["base_url"]}")
    assert api_session["base_url"] == "https://api.open_meteo.com"

"""
import requests
def test_get_weather(api_session,weather_data):
    url = f"https://restapi.amap.com/v3/weather/weatherInfo?key=94b307c675364698e95bdabc2bf45280&city={weather_data["city"]}"
    #发送请求
    response = api_session.get(url)
    print(response.json())
    assert response.status_code == 200
