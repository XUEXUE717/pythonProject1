import pytest
import yaml
import os
import requests

#读取数据
current_dir = os.path.dirname(os.path.abspath(__file__))#动态获取文件所在的文件夹绝对路径——路径解耦
"""with open(os.path.join(current_dir,"test_data.data"),'r',encoding='utf-8') as f:
    data = yaml.safe_load(f)"""

# 2. 向上跳一级 (..) 回到项目根目录，然后进入 data 文件夹
# 注意：第一个参数是 ".."，代表上一级目录
yaml_path = os.path.join(current_dir, '..', 'data', 'test_data.yaml')
with open(yaml_path,'r',encoding='utf-8') as f:
    data = yaml.safe_load(f)

test_data = data['urls_data']
"""urls_data = [
    {"url": "https://www.baidu.com", "expected_code": 200},
    {"url": "https://www.12306.cn", "expected_code": 200},
    {"url": "https://invalid-url-test.com", "expected_code": 404}
]"""
@pytest.mark.parametrize("case",test_data)
def test_url_status(case):
    url = case['url']
    expected_code = case['expected_code']    #实际工作中这里会使用requests.get(case['url'])

    #使用断言
    #如果预期状码是404我们期望它抛出连接异常
    if expected_code == 404:
        with pytest.raises(requests.exceptions.ConnectionError):#老鼠夹（预期下面这句话有个“ConnectionError”跑出来）
            requests.get(url,timeout=2)#被监视的嫌疑对象
    else:
        response = requests.get(url,timeout=2)
        assert response.status_code == expected_code