#基本要求
#创建test_开头文件
#创建test_开头函数
#创建assert断言
#不可自定义参数和返回值
def test_beifan():
    a = 1
    b = 2
    assert a >= b



#执行测试用例（核心逻辑：启用pytest框架，pytest会自动收集和执行用例）
##1.命令行 pytest
##2.import pytest
#pytest.main()#启动pytest测试框架
