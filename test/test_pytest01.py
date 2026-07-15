#使用yield实现数据库连接点前置与后置清理

import pytest


@pytest.fixture
def temp_db():
    #【前置Steup】连接数据库
    print("\n[Setup]正在连接数据库...")
    db = {"status":"connected"}

    yield db  #将db对象传递给测试用例，并在此停止

    #【后置Teardown】测试完后执行清理
    print("\n[Teardown]正在关闭数据库连接...")
    db["status"] = "disconnected"

def test_db_query(temp_db):
    assert temp_db["status"] == "connected"