from api_utils import get_weather

weather = get_weather(39.90, 116.40)  # 北京
print("北京当前温度:", weather["current_weather"]["temperature"], "°C")