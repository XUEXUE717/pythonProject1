from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from  webdriver_manager.chrome import ChromeDriverManager
'''浏览器设置——学习'''
options = Options()
#1.设置浏览器窗口启动时的大小
options.add_argument("--window-size=1920,1080")

#2.开启无头模式（后台静默运行，不弹出浏览器界面，适合CI/CD）
#options.add_argument("--headless")

#3.忽略证书错误（常用于测试签名证书的内网环境）
options.add_argument("--ignore-certificate-errors")

#禁用浏览器弹窗（防止alert阻断自动化执行）
options.add_argument("--disable-popup-blocking")

#启动浏览器
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service,options=options)


###等待机制
###隐式等待

#driver.implicitly_wait(10)  #全局等待，最多等待10秒

###显示等待(强烈推荐)
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

#最多等待10秒，直到“登录按钮”变为可点击状态
wait = WebDriverWait(driver,10)
login_btn = wait.until(EC.element_to_be_clickable(By.ID,"login-btn"))
login_btn.click()

# 其他常用条件：
# EC.presence_of_element_located(...)      # 元素存在于DOM中
# EC.visibility_of_element_located(...)    # 元素可见
# EC.text_to_be_present_in_element(...)    # 元素文本包含特定内容

'''元素定位与基础交互'''

#1 定位元素
element_ID = driver.find_element(By.ID,"username")
element_CSS = driver.find_element(By.CSS_SELECTOR,".form-control")
element_XPATH = driver.find_element(By.XPATH,"//input[@name='password']")

#输入文本，先清空，防止文本追加
element_ID.clear()
element_ID.send_keys("my_username")
#（其他两个元素相同的道理）

#3.点击按钮
element_ID.click()

#4.获取元素信息
text = element_ID.text#获取元素的可见文本
value = element_ID.get_attribute("value")#获取元素点属性值，（如input的value）
is_visible = element_ID.is_displayed()#判断元素是否可见


'''处理浏览器弹窗Alerts'''
#如果页面弹出了原生的JavaScript警告窗，必须切换焦点才能操作
#切换到弹窗
alert = driver.switch_to.alert

#常用操作
alert.accept() #点击确定
alert.dismiss() #点击取消
alert.send_keys() #在弹窗中输入文本
alert.text  #获取弹窗上的提示


'''多窗口与iframe处理'''
#1.多窗口处理
##获取当前窗口句柄
main_window = driver.current_window_handle

#获取所有窗口句柄
all_windows = driver.window_handles

#切换到最新打开的窗口
driver.switch_to.window(all_windows[-1])

#切换到主窗口
driver.switch_to.window(main_window)

'''iframe'''
# 切入 iframe
driver.switch_to.frame("iframe_name_or_id")

# ... 在 iframe 内部进行元素操作 ...

# 切出 iframe（回到主文档）
driver.switch_to.default_content()

'''浏览器清理和退出'''
# 刷新页面
driver.refresh()

# 关闭当前窗口
driver.close()

# 退出浏览器并清理所有相关进程（测试结束后必做）
driver.quit()