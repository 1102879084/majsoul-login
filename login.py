import sys
from time import sleep

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

accounts = int(len(sys.argv[1:]) / 2)
print(f'Config {accounts} accounts', flush=True)

for i in range(accounts):
    email = sys.argv[1 + i]
    passwd = sys.argv[1 + i + accounts]
    print('----------------------------', flush=True)

    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1280,800")
    options.add_argument("--enable-webgl")
    options.add_argument("--ignore-gpu-blocklist")
    options.add_argument("--use-gl=angle")
    options.add_argument("--use-angle=swiftshader")
    options.add_argument("--enable-unsafe-swiftshader")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)

    driver = webdriver.Chrome(options=options)
    driver.get("https://game.maj-soul.net/1/")
    print(f'Account {i+1} loading game...', flush=True)

    try:
        screen = WebDriverWait(driver, 60).until(
            EC.presence_of_element_located((By.TAG_NAME, "canvas"))
        )
    except Exception:
        driver.save_screenshot(f"error_canvas_{i+1}.png")
        driver.quit()
        raise

    try:
        rect = screen.rect
        print(f'Canvas rect: {rect}', flush=True)
    except Exception:
        pass

    sleep(60)

    try:
        driver.save_screenshot(f"step1_before_login_{i+1}.png")
    except Exception:
        pass

    # 1. Input email
    ActionChains(driver)\
        .move_to_element_with_offset(screen, 350, -135)\
        .click()\
        .perform()
    sleep(2)
    ActionChains(driver)\
        .send_keys(email)\
        .perform()
    sleep(3)

    # 2. Input password
    ActionChains(driver)\
        .move_to_element_with_offset(screen, 350, -50)\
        .click()\
        .perform()
    sleep(3)
    ActionChains(driver)\
        .send_keys(passwd)\
        .perform()
    sleep(3)

    # 3. Click login
    ActionChains(driver)\
        .move_to_element_with_offset(screen, 350, 60)\
        .click()\
        .perform()
    print(f'Account {i+1} entering game...', flush=True)

    sleep(60)
    try:
        driver.save_screenshot(f"step2_after_login_{i+1}.png")
    except Exception:
        pass

    # 4. Extra clicks to claim monthly card / dismiss lobby popups
    ActionChains(driver)\
        .move_to_element_with_offset(screen, 200, 60)\
        .click()\
        .perform()
    sleep(5)
    ActionChains(driver)\
        .move_to_element_with_offset(screen, 0, 0)\
        .click()\
        .perform()
    sleep(25)

    try:
        driver.save_screenshot(f"step3_after_claim_{i+1}.png")
    except Exception:
        pass

    print(f'Account {i+1} login completed', flush=True)
    driver.quit()
