from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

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

try:
    # 3. 核心代码：打开百度网站
    driver.get("https://www.baidu.com")

    # 4. 获取当前网页标题，验证是否成功打开
    print("当前网页标题是:", driver.title)

    """
    首先要找到并点击能打开的ai聊天对话框
    按钮id chat-submit-button
    显示等待，确保按钮出现并可点击
    """
    wait = WebDriverWait(driver,10)
    chat_button = wait.until(EC.element_to_be_clickable((By.ID,"chat-submit-button")))
    chat_button.click()
    print("已经点击AI聊天对话框")

    '''点击后，聊天框需要时间加载，再次使用显示等待
    等待目标输入框<textarea id = "chat_textarea">出现在页面上
    这里使用presence_of_element_located表示“只要元素出现在DOM中就好，比element_to_be_clickble更快”
    '''
    search_box = wait.until(EC.presence_of_element_located((By.XPATH,"//textarea[@id='chat-textarea']")))
    print("已经找到输入框")
    search_box.clear()
    search_box.send_keys("自动化测试")  # 在搜索框内输入文字
    print("已经输入文字")

    # 保持浏览器打开 5 秒，方便你观察效果（实际测试中通常不需要 sleep）
    import time

    time.sleep(15)



finally:
    # 5. 测试结束后关闭浏览器，释放资源
    driver.quit()


'''
    先点击，后查找：代码顺序调整为找到按钮，点击按钮，等待新元素出现，操作新元素
    
'''