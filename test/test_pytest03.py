import pytest

@pytest.fixture(params=["Chrome","Firefox","Edge"])
def browser(request):
    #request.param用于获取当前的参数值
    return request.param
def test_browser_compatibility(browser):
    print(f"正在测试浏览器:{browser}")
    assert browser in ["Chrome","Firefox","Edge"]