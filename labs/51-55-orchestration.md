# Labs 51–55: Orchestration and assurance
Authored, execution deferred. Work in a disposable directory, use Python 3.12, and install optional packages only in a virtual environment. Outputs are illustrative, not captured.

## 51: CML topology construction (2.4)
CML separates topology definitions from running node state. Create two IOSv nodes in the GUI, connect GigabitEthernet0/0 on each, and export YAML. Image and interface definitions vary by CML release; use the exported file rather than inventing node definitions. Configure R1 and R2 via console:
```
! R1
interface GigabitEthernet0/0
 ip address 192.0.2.1 255.255.255.252
 no shutdown
router ospf 1
 network 192.0.2.0 0.0.0.3 area 0
! R2 (separate console)
interface GigabitEthernet0/0
 ip address 192.0.2.2 255.255.255.252
 no shutdown
router ospf 1
 network 192.0.2.0 0.0.0.3 area 0
```
Start both nodes before configuring. Verify show ip ospf neighbor and ping peer. Expected FULL adjacency. Challenge: add R2 Loopback0 198.51.100.2/32 and advertise it with network 198.51.100.2 0.0.0.0 area 0; verify R1 show ip route ospf. Break/fix: change R2 area to 1 by removing original network statement and adding area 1; restore area 0. Stop and delete only your disposable lab. Reference: https://developer.cisco.com/docs/modeling-labs/

## 52: GitLab artifact-gated deployment (2.2, 2.3)
Stages control ordering; artifacts transfer build outputs. Create intent.json containing {"vlan":47}. Create .gitlab-ci.yml:
```yaml
image: python:3.12-slim
stages: [build, precheck, deploy, postcheck]
build:
  stage: build
  script:
    - python -c 'import json; print(json.load(open("intent.json"))["vlan"])' > plan.txt
  artifacts:
    paths: [plan.txt]
precheck:
  stage: precheck
  script:
    - python -c 'assert 1 <= int(open("plan.txt").read()) <= 4094'
deploy:
  stage: deploy
  when: manual
  allow_failure: false
  script:
    - cp plan.txt simulated-state.txt
  artifacts:
    paths: [simulated-state.txt]
postcheck:
  stage: postcheck
  script:
    - cmp plan.txt simulated-state.txt
```
Commit in disposable GitLab project with isolated runner. Expected: build and precheck pass, manual deployment waits, postcheck passes after approval. No device writes occur. Challenge: reject reserved VLAN 1002–1005; solution add assert int(open("plan.txt").read()) not in range(1002,1006). Break/fix: VLAN 5000 blocks deployment; restore 47. Verify artifact content and pipeline status. Delete scratch project/artifacts after exercise. Reference: https://docs.gitlab.com/ci/

## 53: NetBox read-only inventory adapter (2.6, 1.6)
Use NetBox API token with read permission; token format depends on version. This example uses legacy Token scheme, not v2 bearer tokens. Install requests; set NETBOX_ORIGIN and NETBOX_TOKEN securely. Save inventory.py:
```python
import os, requests
from urllib.parse import urlsplit
base=os.environ["NETBOX_ORIGIN"].rstrip("/")
assert urlsplit(base).scheme=="https"
origin=urlsplit(base).netloc
url=base+"/api/dcim/devices/"
seen=set()
devices={}
with requests.Session() as s:
    s.headers["Authorization"]="Token "+os.environ["NETBOX_TOKEN"]
    while url:
        p=urlsplit(url)
        if p.scheme!="https" or p.netloc!=origin or url in seen or len(seen)>=100:
            raise ValueError("unsafe pagination")
        seen.add(url)
        r=s.get(url,timeout=20,allow_redirects=False)
        if r.status_code!=200: raise RuntimeError(r.status_code)
        page=r.json()
        for d in page["results"]:
            devices[d["id"]]=d["name"]
        url=page["next"]
print(sorted(devices.items()))
```
Run python inventory.py. Expected sorted ID/name pairs. Challenge: retain only active devices; solution guard assignment with if d["status"]["value"]=="active". Break/fix: expired token should fail, not return empty inventory; replace token. Compare count to API count for unfiltered run and investigate concurrent edits. Cleanup unset NETBOX_TOKEN; no writes. Reference: https://netbox.readthedocs.io/en/stable/integrations/rest-api/

## 54: pyATS AEtest lifecycle (3.4)
AEtest separates setup, tests and cleanup. Install pyats in venv. Save assurance.py:
```python
from pyats import aetest
class Setup(aetest.CommonSetup):
    @aetest.subsection
    def fixture(self):
        self.parent.parameters["neighbors"]={"R2":"FULL","R3":"FULL"}
class Adjacency(aetest.Testcase):
    @aetest.test
    def check(self,neighbors):
        for peer in ("R2","R3"):
            if neighbors.get(peer)!="FULL":
                self.failed(f"{peer} not FULL")
class Cleanup(aetest.CommonCleanup):
    @aetest.subsection
    def release(self):
        self.parent.parameters.pop("neighbors",None)
if __name__=="__main__":
    aetest.main()
```
Run python assurance.py. Expected passed testcase. Challenge: add R4 to required peers and fixture; solution extend both collections. Break/fix: set R3 DOWN; expect failed testcase. Restore FULL. Live extension: load testbed, connect, parse show ip ospf neighbor with Genie, normalize platform-specific schema, disconnect in cleanup. This fixture is not a Genie parser test. Cleanup scratch file. Reference: https://developer.cisco.com/docs/pyats/

## 55: FastMCP client/server round trip (4.3, 4.2)
MCP exposes typed tools through a protocol; direct Python dispatch alone is not MCP. Install fastmcp in isolated venv. Save server.py:
```python
from fastmcp import FastMCP
mcp=FastMCP("inventory")
@mcp.tool
def lookup(device: str) -> dict:
    inventory={"R1":{"role":"core"},"R2":{"role":"edge"}}
    return {"found":device in inventory,"data":inventory.get(device)}
if __name__=="__main__":
    mcp.run()
```
Save client.py:
```python
import asyncio
from fastmcp import Client
async def main():
    async with Client("server.py") as c:
        print([t.name for t in await c.list_tools()])
        print(await c.call_tool("lookup",{"device":"R1"}))
        print(await c.call_tool("lookup",{"device":"R9"}))
asyncio.run(main())
```
Run python client.py from scratch directory. Expected lookup tool listed; R1 found true, R9 false. Challenge: add read-only list_devices tool returning sorted names; solution move inventory to module scope and decorate def list_devices(): return sorted(inventory). Break/fix: call nonexistent tool; expect protocol/tool error, not fabricated result. Restore name. No network devices or model required. Cleanup remove scratch files and deactivate venv. Reference: https://gofastmcp.com/
