# Controller API practical workbook (labs 41–46)

Status: authored, not executed. All examples are read-only. Use isolated sandbox endpoints, trusted CA certificates, least-privilege credentials. Never commit credentials. Python 3.12 and requests required.

## Shared executable client (save as controller.py)
```python
import os, sys, requests
from urllib.parse import urlsplit

def main():
    platform = sys.argv[1]
    base = os.environ["API_BASE"].rstrip("/")
    assert urlsplit(base).scheme == "https"
    s = requests.Session()
    s.verify = os.environ.get("API_CA", True)
    s.headers["Accept"] = "application/json"
    def request(method, path, **kwargs):
        response = s.request(method, base + path, timeout=30,
                             allow_redirects=False, **kwargs)
        if not 200 <= response.status_code < 300:
            raise RuntimeError(f"HTTP {response.status_code}")
        return response
    if platform == "ise":
        s.auth = (os.environ["API_USER"], os.environ["API_PASSWORD"])
        path = "/ers/config/networkdevice"
    elif platform == "catalyst":
        token = request("POST", "/dna/system/api/v1/auth/token",
                        auth=(os.environ["API_USER"], os.environ["API_PASSWORD"])).json()["Token"]
        s.headers["X-Auth-Token"] = token
        path = "/dna/intent/api/v1/network-device"
    elif platform == "aci":
        request("POST", "/api/aaaLogin.json", json={"aaaUser":{"attributes":{
            "name":os.environ["API_USER"],"pwd":os.environ["API_PASSWORD"]}}})
        path = "/api/node/class/fvTenant.json"
    elif platform == "meraki":
        s.headers["Authorization"] = "Bearer " + os.environ["API_TOKEN"]
        path = "/api/v1/organizations"
    elif platform == "webex":
        s.headers["Authorization"] = "Bearer " + os.environ["API_TOKEN"]
        path = "/v1/rooms"
    elif platform == "sdwan":
        request("POST", "/j_security_check", data={
            "j_username":os.environ["API_USER"],"j_password":os.environ["API_PASSWORD"]})
        token = request("GET", "/dataservice/client/token")
        if token.text.strip() and "html" not in token.headers.get("Content-Type",""):
            s.headers["X-XSRF-TOKEN"] = token.text.strip()
        path = "/dataservice/device"
    else:
        raise ValueError("unknown platform")
    result = request("GET", path).json()
    # Avoid logging sensitive inventory; print envelope only.
    print(type(result).__name__, sorted(result) if isinstance(result,dict) else len(result))
if __name__ == "__main__":
    main()
```

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install requests
read -rp 'HTTPS origin: ' API_BASE
export API_BASE
read -rp 'Username: ' API_USER
read -rsp 'Password: ' API_PASSWORD; echo
export API_USER API_PASSWORD
# For token-based labs instead:
read -rsp 'Token: ' API_TOKEN; echo
export API_TOKEN
```
Set API_CA to the trusted CA bundle when necessary. Check endpoint and authentication details for your installed release. API_BASE is origin only, no API suffix. No live output has been captured.

| Lab | Platform | Command | Expected illustrative response | Theory |
|---|---|---|---|---|
| 41 | ISE | python controller.py ise | dict containing SearchResult | ERS Basic authentication, network-device inventory, separate OpenAPI surface |
| 42 | Catalyst Center | python controller.py catalyst | dict containing response | exchange Basic credentials for token, then X-Auth-Token |
| 43 | ACI | python controller.py aci | dict containing imdata | managed-object classes, distinguished names, cookie session |
| 44 | Meraki | python controller.py meraki | list and count | organization/network hierarchy, bearer key, Link pagination |
| 45 | SD-WAN | python controller.py sdwan | dict containing data | session cookie, CSRF token, manager inventory |
| 46 | Webex | python controller.py webex | dict containing items | bearer scopes, rooms and messaging, Link pagination |

## Practical tasks and worked solutions
- 41: Extract device names from SearchResult.resources; solution: [x["name"] for x in result["SearchResult"]["resources"]]. Follow nextPage.href only after checking same origin; never assume all devices fit in one result.
- 42: Extract management IPs from response; solution: [x["managementIpAddress"] for x in result["response"]]. A successful token exchange does not prove inventory permission.
- 43: Extract tenant names; solution: [x["fvTenant"]["attributes"]["name"] for x in result["imdata"]]. Class queries return multiple objects, whereas an MO query targets a distinguished name.
- 44: Extract organization IDs; solution: [x["id"] for x in result]. Preserve IDs as strings. On 429 honor Retry-After, with bounded retries.
- 45: Extract system IPs; solution: [x["system-ip"] for x in result["data"]]. HTML login response is not evidence of authentication; require a successful JSON inventory response.
- 46: Extract room IDs; solution: [x["id"] for x in result["items"]]. Never log message content unnecessarily. Use scoped access; a bot sees only rooms it can access.

For each lab, insert the corresponding expression after result assignment, using synthetic fixtures first. Independent challenge: return sorted unique identifiers, reject missing fields, and distinguish empty inventory from HTTP failure. Worked solution: wrap the expression in sorted(set(...)); allow KeyError to fail the job instead of substituting an empty result.

## Break/fix and verification
For each platform, use invalid credentials in an authorized sandbox once, then restore valid credentials. Expect non-success HTTP status or JSON decoding failure; do not retry authentication indefinitely. Change API_CA to a nonexistent file, confirm connection fails, restore trusted CA. Compare inventory counts against controller GUI; document pagination gaps instead of declaring complete inventory. Never disable TLS verification. Verify that no configuration changed. Cleanup: unset API_PASSWORD API_TOKEN API_USER API_BASE API_CA; deactivate. No device rollback is needed because the workbook performs reads only.

Official references: https://developer.cisco.com/docs/identity-services-engine/ ; https://developer.cisco.com/docs/dna-center/ ; https://developer.cisco.com/docs/aci/ ; https://developer.cisco.com/meraki/api-v1/ ; https://developer.cisco.com/docs/sdwan/ ; https://developer.webex.com/docs/api/v1/rooms/list-rooms

Objective mapping: 1.6, 3.6. Live and offline execution deferred; pagination implementation is covered separately in lab 29.