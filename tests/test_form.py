from selenium.webdriver.common.by import By


def test_success_login(driver):
    driver.get('https://the-internet.herokuapp.com/login')

    login = driver.find_element(By.NAME, 'username')
    login.send_keys('tomsmith')

    password = driver.find_element(By.NAME, 'password')
    password.send_keys('SuperSecretPassword!')

    submit_button = driver.find_element(By.TAG_NAME, 'button')
    submit_button.click()

    success_flash = driver.find_element(By.ID, 'flash')

    assert 'You logged into a secure area!' in success_flash.text

def test_unsuccessful_username (driver):
    driver.get('https://the-internet.herokuapp.com/login')

    login = driver.find_element(By.NAME, 'username')
    login.send_keys('James')

    password = driver.find_element(By.NAME, 'password')
    password.send_keys('SuperSecretPassword!')

    submit_button = driver.find_element(By.TAG_NAME, 'button')
    submit_button.click()

    unsuccess_flash = driver.find_element(By.ID, 'flash')

    assert 'Your username is invalid!' in unsuccess_flash.text

def test_unsuccessful_password (driver):
    driver.get('https://the-internet.herokuapp.com/login')

    login = driver.find_element(By.NAME, 'username')
    login.send_keys('tomsmith')

    password = driver.find_element(By.NAME, 'password')
    password.send_keys('Bond')

    submit_button = driver.find_element(By.TAG_NAME, 'button')
    submit_button.click()

    unsuccess_flash = driver.find_element(By.ID, 'flash')

    assert 'Your password is invalid!' in unsuccess_flash.text