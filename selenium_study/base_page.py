'''浏览器设置封装'''

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import logging

# 配置日志，方便排查问题
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class BasePage:
    """
    封装 Selenium 常用操作的基础页面类
    """
    def __init__(self, driver):
        """
        初始化方法，接收一个 WebDriver 实例
        """
        self.driver = driver
        self.timeout = 10  # 默认显式等待超时时间（秒）

    def find_element(self, locator):
        """
        封装显式等待查找元素
        :param locator: 定位器元组，如 (By.ID, "username")
        :return: 找到的 WebElement 对象
        """
        logger.info(f"正在定位元素: {locator}")
        try:
            element = WebDriverWait(self.driver, self.timeout).until(
                EC.presence_of_element_located(locator)
            )
            return element
        except TimeoutException:
            logger.error(f"元素定位超时: {locator}")
            raise

    def click(self, locator):
        """
        封装点击操作（等待元素可点击后再点击）
        """
        logger.info(f"正在点击元素: {locator}")
        try:
            element = WebDriverWait(self.driver, self.timeout).until(
                EC.element_to_be_clickable(locator)
            )
            element.click()
        except TimeoutException:
            logger.error(f"元素点击超时或不可点击: {locator}")
            raise

    def input_text(self, locator, text):
        """
        封装输入操作（先清空再输入）
        """
        logger.info(f"正在输入文本 '{text}' 到元素: {locator}")
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        """
        获取元素的可见文本
        """
        element = self.find_element(locator)
        return element.text

    def open_url(self, url):
        """
        封装打开网址操作
        """
        logger.info(f"正在打开网址: {url}")
        self.driver.get(url)