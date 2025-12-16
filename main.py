from selenium import webdriver
from selenium.webdriver.common.by import By

from config.configuration_loader_impl import EnvConfigurationLoader

def chrome_webdriver_setup():
    return webdriver.Chrome()

def check_if_logged_in():
    return True

def check_if_chat_gpt_is_open():
    return True

def check_if_prompt_opened():
    maybe_lateral_prompt = (chrome_webdriver_setup()
                            .find_element(By.XPATH, '//*[@id="radix-_r_6_"]/div/div[2]/div/button[1]/div'))
    if maybe_lateral_prompt is not None:
        return True
    else:
        return False

def main():
    loader = EnvConfigurationLoader(".env")
    loader.load()

    driver = webdriver.Chrome()
    driver.get(loader.get("CHAT_GPT_URL"))
    driver.maximize_window()
    driver.implicitly_wait(50)

    search_space = driver.find_element(By.XPATH, '//*[@id="prompt-textarea"]/p')
    search_space.send_keys(loader.get("CHAT_GPT_PROMPT"))

    if(check_if_prompt_opened()):
        driver.find_element(By.XPATH, '//*[@id="radix-_r_6_"]/div/div[2]/div/button[1]/div').click()
    else:
        print("No prompt opened")

    submit_button = driver.find_element(By.XPATH, '//*[@id="composer-submit-button"]')
    submit_button.click()

    driver.quit()

if __name__ == "__main__":
    main()