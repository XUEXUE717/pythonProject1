import requests


def get_weather(city_lat: float = 31.23, city_lon: float = 121.47) -> dict:
    """
    获取指定经纬度的当前天气（使用 Open-Meteo 免费 API）
    默认参数：上海经纬度
    """
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": city_lat,
        "longitude": city_lon,
        "current_weather": True
    }

    response = requests.get(url, params=params)
    response.raise_for_status()  # 自动抛出 HTTP 错误

    return response.json()


# 示例调用（可选）
if __name__ == "__main__":
    weather = get_weather()
    print("当前温度:", weather["current_weather"]["temperature"], "°C")