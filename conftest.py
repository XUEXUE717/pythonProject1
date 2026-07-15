import pytest
import requests


#全局共享的api会话，整个测试过程中只建立一次连接，节约资源


@pytest.fixture(scope="session")
#作用域：function,class,module,package(包，必须在当前文件下),session（必须在当前文件下，全局）

def api_session01():
    #提供一个全局共享的api会话
    print("\n[全局Setup]正在建立全局网络连接...")
    session = requests.Session()
    session.headers.update({"User-Agent":"Pytest-AutoTest"})

    yield session

    print("\n[全局Teardown]正在断开全局网络连接...")
    session.close()

#参数化点天气数据Fixture（一次定义，多组数据的运行）
@pytest.fixture(params = [
    {"city": "上海", "lat": 31.23, "lon": 121.47},
    {"city": "北京", "lat": 39.90, "lon": 116.40},
    {"city": "广州", "lat": 23.13, "lon": 113.26}
])
def weather_data(request):
    "提供多组城市点经纬度数据"
    return request.param


##把发送请求抽离成Fixture（解决复用问题）
@pytest.fixture(scope="session")
def api_session():
    session = requests.Session()
    yield session
    session.close()

@pytest.fixture(params=[
    {"city": "上海", "lat": 31.23, "lon": 121.47},
    {"city": "北京", "lat": 39.90, "lon": 116.40},
    {"city": "广州", "lat": 23.13, "lon": 113.26}
])
def weather_data(request):
    return request.param

@pytest.fixture(scope="session")
def amap_session():
    """高德API的公共会话"""
    session = requests.Session()
    #把key放这里，以后换环境只需要修改这里
    session.params={"key":"94b307c675364698e95bdabc2bf45280"}

    yield session

    session.close()
