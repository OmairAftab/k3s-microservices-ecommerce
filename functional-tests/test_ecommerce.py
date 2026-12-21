from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def product_card(driver, product_name):
    return driver.find_element(
        By.XPATH,
        f"//article[contains(@class,'product-card')]"
        f"[.//h2[normalize-space()='{product_name}']]"
    )


def test_homepage_and_services(browser):
    wait = WebDriverWait(browser, 20)

    assert browser.title is not None
    assert browser.find_element(By.TAG_NAME, "h1").text == "DevOps Laptop Store"

    wait.until(
        lambda d: all(
            "up" in pill.text.lower()
            for pill in d.find_elements(By.CLASS_NAME, "status-pill")
        )
    )

    assert len(browser.find_elements(By.CLASS_NAME, "status-pill")) == 3


def test_product_listing(browser):
    wait = WebDriverWait(browser, 20)

    wait.until(
        lambda d: len(d.find_elements(By.CLASS_NAME, "product-card")) == 10
    )

    names = [
        card.find_element(By.TAG_NAME, "h2").text
        for card in browser.find_elements(By.CLASS_NAME, "product-card")
    ]

    assert "Lenovo ThinkPad E14" in names
    assert "Dell Latitude 5440" in names


def test_product_search(browser):
    search = browser.find_element(
        By.CSS_SELECTOR,
        "input[placeholder='Search laptops, keyboards, accessories...']"
    )

    search.send_keys("ThinkPad")

    WebDriverWait(browser, 10).until(
        lambda d: len(d.find_elements(By.CLASS_NAME, "product-card")) == 1
    )

    assert browser.find_element(
        By.CSS_SELECTOR, ".product-card h2"
    ).text == "Lenovo ThinkPad E14"


def test_category_filter(browser):
    keyboard_tab = browser.find_element(
        By.XPATH,
        "//div[contains(@class,'category-tabs')]//button[normalize-space()='Keyboards']"
    )

    keyboard_tab.click()

    WebDriverWait(browser, 10).until(
        lambda d: len(d.find_elements(By.CLASS_NAME, "product-card")) == 2
    )

    names = [
        card.find_element(By.TAG_NAME, "h2").text
        for card in browser.find_elements(By.CLASS_NAME, "product-card")
    ]

    assert "Logitech MX Keys" in names
    assert "Razer Mechanical Keyboard" in names


def test_inventory_check(browser):
    card = product_card(browser, "Lenovo ThinkPad E14")

    card.find_element(
        By.XPATH,
        ".//button[normalize-space()='Check inventory']"
    ).click()

    inventory = WebDriverWait(browser, 10).until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "inventory-box")
        )
    )

    assert "12 units in lab-a" in inventory.text


def test_add_and_remove_cart_item(browser):
    card = product_card(browser, "Lenovo ThinkPad E14")

    card.find_element(
        By.XPATH,
        ".//button[normalize-space()='Add to cart']"
    ).click()

    wait = WebDriverWait(browser, 10)

    message = wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME, "message"))
    )
    assert "Lenovo ThinkPad E14 added to cart" in message.text

    cart_item = wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME, "cart-item"))
    )
    assert "Lenovo ThinkPad E14" in cart_item.text

    cart_item.find_element(By.CLASS_NAME, "remove").click()

    wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME, "empty"))
    )

    assert "Cart is empty." in browser.find_element(
        By.CLASS_NAME, "empty"
    ).text


def test_checkout_workflow(browser):
    card = product_card(browser, "Lenovo ThinkPad E14")

    card.find_element(
        By.XPATH,
        ".//button[normalize-space()='Add to cart']"
    ).click()

    checkout_button = browser.find_element(By.CLASS_NAME, "checkout")
    checkout_button.click()

    message = WebDriverWait(browser, 10).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "message"))
    )

    assert "Checkout confirmed:" in message.text

    WebDriverWait(browser, 10).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "empty"))
    )

    assert "Cart is empty." in browser.find_element(
        By.CLASS_NAME, "empty"
    ).text
