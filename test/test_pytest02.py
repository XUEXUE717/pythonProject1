#示例2：Fixture之间的依赖与组合
#互相调用，实现逻辑点解耦和复用
import pytest

@pytest.fixture
def base_url():
    return  "http://localhost:8080"

@pytest.fixture
def login_url(base_url): #依赖base_url
    return f"{base_url}/login"

def test_login_path(login_url):
    assert login_url == "http://localhost:8080/login"