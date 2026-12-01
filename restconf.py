import os
from urllib.parse import quote
from lab import session
s = session()
s.auth = (os.environ['DEVICE_USER'], os.environ['DEVICE_PASSWORD'])
s.headers.update({'Accept':'application/yang-data+json','Content-Type':'application/yang-data+json'})
url = 'https://' + os.environ['DEVICE_HOST'] + '/restconf/data/ietf-interfaces:interfaces/interface=' + quote(os.environ['DEVICE_INTERFACE'],safe='')
r = s.get(url,timeout=15); r.raise_for_status(); print(r.json())
