import pytest
from unittest.mock import Mock
from sprint1.api_client import paginate

def response(items,next_url=None,status=200):
    r=Mock(status_code=status)
    r.json.return_value=(items,next_url)
    return r

def decode(r): return r.json()

def test_pages():
    s=Mock()
    s.get.side_effect=[response([1],'/two'),response([2])]
    assert list(paginate(s,'https://lab.example/one',decode))==[1,2]

@pytest.mark.parametrize('next_url',['https://other.example/two','/one','http://lab.example/two'])
def test_reject(next_url):
    s=Mock()
    s.get.return_value=response([1],next_url)
    with pytest.raises(ValueError): list(paginate(s,'https://lab.example/one',decode))
    assert s.get.call_count==1

def test_redirect():
    s=Mock()
    s.get.return_value=response([],status=302)
    with pytest.raises(RuntimeError): list(paginate(s,'https://lab.example/one',decode))

def test_limit():
    s=Mock()
    s.get.return_value=response([1],'/two')
    with pytest.raises(RuntimeError): list(paginate(s,'https://lab.example/one',decode,max_pages=1))
