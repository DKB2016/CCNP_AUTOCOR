import os, re, ipaddress, yaml, requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

def validate(data):
    seen = set()
    for v in data['vlans']:
        i, n = v['id'], v['name']
        if type(i) is not int or not 1 <= i <= 4094 or i in seen:
            raise ValueError('Invalid or duplicate VLAN')
        if not re.fullmatch(r'[A-Z][A-Z0-9_]{0,31}', n):
            raise ValueError('Invalid name')
        seen.add(i)
    return data

def render(data):
    return '\n'.join(f"vlan {v['id']}\n name {v['name']}" for v in validate(data)['vlans'])

def session():
    s = requests.Session()
    s.verify = os.getenv('LAB_CA', True)
    s.mount('https://', HTTPAdapter(max_retries=Retry(total=3, backoff_factor=1, status_forcelist=[429,502,503,504], allowed_methods={'GET','HEAD'})))
    return s

if __name__ == '__main__':
    with open('desired.yml') as f:
        print(render(yaml.safe_load(f)))
