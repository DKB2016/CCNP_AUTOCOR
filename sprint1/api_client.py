from urllib.parse import urljoin,urlsplit
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

def origin(url):
    p=urlsplit(url)
    if p.scheme!='https' or not p.hostname or p.username or p.password:
        raise ValueError('Expected HTTPS origin without credentials')
    return p.scheme,p.hostname,p.port or 443

def paginate(session,start,decode,max_pages=100):
    expected=origin(start)
    seen=set()
    url=start
    for _ in range(max_pages):
        if origin(url)!=expected or url in seen:
            raise ValueError('Foreign origin or pagination loop')
        seen.add(url)
        r=session.get(url,timeout=15,allow_redirects=False)
        if r.status_code!=200:
            raise RuntimeError(f'Unexpected HTTP {r.status_code}')
        items,next_url=decode(r)
        yield from items
        if not next_url: return
        url=urljoin(url,next_url)
    raise RuntimeError('Page limit exceeded')

def session():
    s=requests.Session()
    s.mount('https://',HTTPAdapter(max_retries=Retry(total=3,allowed_methods={'GET','HEAD'},status_forcelist=[429,502,503,504],backoff_factor=1)))
    return s
