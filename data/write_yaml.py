#读取yaml
import yaml

#使用with语句打开文件，自动管理资源
#必须指定encoding = 'utf-8'防止中文乱码
with open("test_data.yaml",'r',encoding="utf-8") as f:
    data = yaml.safe_load(f)  #使用safe_load解析python的字典或者列表
print(data)
print(data['test_cases'][0])