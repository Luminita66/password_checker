import hashlib
import requests
import urllib.request


def check_response(r: str, s: str) -> str:
    answer = f'not found in known breaches'
    for l in r.splitlines():
        reported_suffix, cnt = l.split(':')
        if reported_suffix == s:
            answer = f'Found {cnt} times in breaches!'
            break
    return answer

def invoke_api_1(uri: str, s: str) -> str:
    response = requests.get(uri)
    if response.status_code != 200:
        raise RuntimeError(f'Error fetching: {response.status_code} check api')
    result = check_response(response.text, s)
    # print(f'{result}')
    return result

def invoke_api_2(uri: str, s: str) -> str:
    req = urllib.request.Request(uri, headers={'User-Agent': 'MyPasswordChecker'})
    with urllib.request.urlopen(req) as response:
        if response.status != 200:
            raise RuntimeError(f'Error fetching: {response.status} check api')
        body = response.read().decode('utf-8')
    result = check_response(body, s)
    # print(f'{result}')
    return result

if __name__ == '__main__':
    pw = input('Password to check for leaks: ') #'passw_______ord123'
    sha1_hash = hashlib.sha1(pw.encode('utf-8')).hexdigest().upper()
    # print(sha1_hash)
    prefix = sha1_hash[:5]  # first 5 chars
    suffix = sha1_hash[5:]  # remaining chars
    url = f'https://api.pwnedpasswords.com/range/{prefix}'

    # 1 using requests library
    print(f'Using requests library: {pw} {invoke_api_1(url, suffix)}')

    # 2 using urllib.request library
    print(f'Using urllib library  : {pw} {invoke_api_2(url, suffix)}')
