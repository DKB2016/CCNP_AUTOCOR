import pytest
from lab import validate, render

def test_valid():
    assert render({'vlans':[{'id':10,'name':'USERS'}]}) == 'vlan 10\n name USERS'

@pytest.mark.parametrize('v', [{'id':0,'name':'X'}, {'id':True,'name':'X'}, {'id':10,'name':'X\nshutdown'}])
def test_invalid(v):
    with pytest.raises(ValueError): validate({'vlans':[v]})

def test_duplicate():
    with pytest.raises(ValueError): validate({'vlans':[{'id':10,'name':'X'}]*2})
