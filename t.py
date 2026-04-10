import requests
resp = requests.get("http://172.20.10.2/data")
print(resp.text)