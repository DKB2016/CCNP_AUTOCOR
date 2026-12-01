import argparse, os
from netmiko import ConnectHandler
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--apply',action='store_true')
    a=p.parse_args()
    with ConnectHandler(device_type='cisco_ios',host=os.environ['DEVICE_HOST'],username=os.environ['DEVICE_USER'],password=os.environ['DEVICE_PASSWORD'],ssh_strict=True,system_host_keys=True,conn_timeout=10) as c:
        print(c.send_command('show vlan brief'))
        if a.apply:
            c.send_config_set(['vlan 10','name USERS','vlan 20','name SERVERS'],error_pattern=r'% (Invalid|Incomplete|Ambiguous)')
            print(c.send_command('show vlan brief'))
if __name__=='__main__': main()
