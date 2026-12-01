import argparse, os
from urllib.parse import quote
import requests

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--description')
    a=p.parse_args()
    name=os.environ['DEVICE_INTERFACE']
    url='https://'+os.environ['DEVICE_HOST']+'/restconf/data/ietf-interfaces:interfaces/interface='+quote(name,safe='')
    with requests.Session() as s:
        s.auth=(os.environ['DEVICE_USER'],os.environ['DEVICE_PASSWORD'])
        s.verify=os.environ['LAB_CA']
        s.headers.update({'Accept':'application/yang-data+json','Content-Type':'application/yang-data+json'})
        def read():
            r=s.get(url,timeout=15,allow_redirects=False)
            if r.status_code!=200: raise RuntimeError(f'GET status {r.status_code}')
            return r.json()
        print('Before:',read())
        if a.description is not None:
            r=s.patch(url,json={'ietf-interfaces:interface':{'name':name,'description':a.description}},timeout=15,allow_redirects=False)
            if r.status_code not in (200,204): raise RuntimeError(f'PATCH status {r.status_code}')
            after=read()
            entry=after['ietf-interfaces:interface']
            if isinstance(entry,list): entry=entry[0]
            if entry['description']!=a.description: raise RuntimeError('Verification failed')
            print('Verified:',after)
if __name__=='__main__': main()
