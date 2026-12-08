import hashlib
import requests
import urllib.request

def check_response(r: text, s: str) -> str:
    answer = f'not found in known breaches'
    for l in r.splitlines():
        reported_suffix, cnt = l.split(':')
        if reported_suffix == s:
            answer = f'Found {cnt} times in breaches!'
            break
    return answer

# hardcoded password
pw = 'passw_____ord123'
sha1_hash = hashlib.sha1(pw.encode('utf-8')).hexdigest().upper()
print(sha1_hash)

prefix = sha1_hash[:5]  # first 5 chars
suffix = sha1_hash[5:]  # last 5 chars

url = f'https://api.pwnedpasswords.com/range/{prefix}'
# 1 using requests library
response = requests.get(url).text
result = check_response(response, suffix)
print(f'{pw} {result}')

# 2 using urllib.request library
req = urllib.request.Request(url, headers={'User-Agent': 'MyPasswordChecker'})
with urllib.request.urlopen(req) as response:
    body = response.read().decode('utf-8')

result = check_response(body, suffix)
print(f'{pw} {result}')