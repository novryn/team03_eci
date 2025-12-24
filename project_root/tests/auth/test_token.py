import os

def test_token(driver, login):
    token = driver.execute_script(
        "return window.localStorage.getItem('accessToken');"
    )
    assert token is not None

    os.makedirs(".auth", exist_ok=True)

    token_path = os.path.join(".auth", "token.txt")
    with open(token_path, "w", encoding="utf-8") as f:
        f.write(token)

    print("✅ accessToken 저장 완료:", token_path)