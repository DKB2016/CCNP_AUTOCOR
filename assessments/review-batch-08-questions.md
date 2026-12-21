# Review batch 08 — questions

Closed-book practice; choose the stated number of options.

## Z054

Refer to the exhibit. Python 3.12, Requests 2.32 and Meraki Dashboard API v1. A read-only organization collector permits one more attempt before its deadline. The times below use the caller’s monotonic clock. A scheduler enforces the hard deadline. Treat the trace as illustrative.

```text
t=27.0  GET /api/v1/organizations/667540/devices -> 429
        Retry-After: 12
t=27.0  request_budget_remaining=1 deadline=45.0
```

Which retry policy respects the response and the deadline? (Choose one.)

A. Retry at t=27 with a 12-second read timeout.
B. Retry at t=32 and cancel at t=45 if the response stalls.
C. Wait until t=39 and allow the attempt to finish even if it exceeds the deadline.
D. Wait until t=39 and allow one GET under the remaining six-second hard deadline.

---

## Z056

Refer to the exhibit. Cisco ACI APIC 6.0. A read-only audit already has a trusted APIC session and the distinguished name of a tenant. It must retrieve that tenant and its immediate bridge-domain children in one response. A similarly named application profile exists in a different tenant. The earlier result below is illustrative.

```json
{
  "totalCount": "1",
  "imdata": [
    {"fvTenant": {"attributes": {"dn": "uni/tn-LAB", "name": "LAB"}}}
  ]
}
```

Which request meets the audit scope? (Choose one.)

A. `GET /api/class/fvBD.json?query-target=self`
B. `GET /api/mo/uni/tn-LAB.json?query-target=children&target-subtree-class=fvBD`
C. `GET /api/mo/uni/tn-LAB.json?rsp-subtree=children&rsp-subtree-class=fvBD`
D. `GET /api/mo/uni/tn-LAB.json?rsp-subtree=full&rsp-subtree-class=fvAp`

---

## Z058

Refer to the exhibit. Python 3.12, Requests 2.32 and Webex REST API v1. A moderation tool is authorized to remove its own bot’s test message. It calls Delete a Message and receives the illustrative, complete status and header excerpt below. A job wrapper currently marks this deletion as failed when an exception occurs.

```python
def delete_message(session, message_id):
    response = session.delete(
        f"https://webexapis.com/v1/messages/{message_id}",
        timeout=5,
    )
    response.raise_for_status()
    return {"deleted": response.json()["id"]}

# DELETE /v1/messages/Y2lzY29zcGFyazovL21lc3NhZ2VzLzQz
# HTTP/1.1 204 No Content
# Trackingid: ROUTER_01_example
```

Which change makes the wrapper report the observed response correctly? (Choose one.)

A. Handle 204 as a successful deletion with no response document and return the requested ID from local context.
B. Parse the empty body as an empty JSON object and require a response `id`.
C. Retry the deletion until the same endpoint returns HTTP 200 and a JSON document.
D. Add `Accept: application/json` and require the server to return the deleted object.

---

## Z059

Refer to the exhibit. Python 3.12 and PyJWT 2.10. An internal controller proxy uses an issuer that signs tokens for multiple services with the same trusted key. It requires a signed token intended for `edge-inventory`, with an unexpired `exp` claim. The example below is a decoded fixture with no credentials.

```python
import jwt

policy = {"iss": "https://id.example.net", "aud": "edge-inventory"}
claims_from_example_token = {
    "iss": "https://id.example.net",
    "aud": "weekly-reporting",
    "exp": 1797000000,
}
# Validation time in the fixture: 1796999700.
# The token signature is valid under the configured RS256 key.
```

Which pair of decoder settings enforces both policy requirements in addition to the pinned signature algorithm and issuer? (Choose one.)

A. `audience=policy['aud'], options={'verify_exp': False}`
B. `options={'require': ['aud', 'exp'], 'verify_aud': False}`
C. `audience=policy['aud'], options={'require': ['exp']}`
D. `audience=claims_from_example_token['aud'], options={'require': ['exp']}`

---

## Z062

Refer to the exhibit. Cisco ISE 3.3 Patch 1 ERS on its configured 9060 listener, using an approved read-only account over verified TLS. The collector already read all list pages and checked stable unique IDs. To reconcile the management address it now needs each device’s detailed record. The exhibit is a shortened illustrative list response.

```json
{
  "SearchResult": {
    "total": 1,
    "resources": [
      {
        "id": "a1e3eb8e-34ee-4a77-9a1c-393163054820",
        "name": "edge-r1",
        "link": {
          "rel": "self",
          "href": "https://ise.example.net:9060/ers/config/networkdevice/a1e3eb8e-34ee-4a77-9a1c-393163054820",
          "type": "application/json"
        }
      }
    ]
  }
}
```

What additional request should a collector send to its configured ISE ERS origin for this record? (Choose one.)

A. `GET /ers/config/networkdevice?size=100` and read IPAddress from the resulting list summary.
B. `GET /ers/config/networkdevice/a1e3eb8e-34ee-4a77-9a1c-393163054820` and validate the detail response before using its address.
C. `GET /ers/config/networkdevice/edge-r1` because names occupy the ID slot.
D. `POST /ers/config/networkdevice` with the summary ID to request expansion.

---

## Z063

Refer to the exhibit. Webex REST API v1. A notification bot must post to the approved private group space Deployments. A human member can see the space, but an administrator confirms the bot has never been added. The bot’s valid token is used for the following illustrative completed room listing with no further pages.

```http
GET /v1/rooms HTTP/1.1
Host: webexapis.com
Authorization: Bearer [bot token]

HTTP/1.1 200 OK
Content-Type: application/json

{"items":[{"id":"Y2lzY29zcGFyazovL3Jvb21zLzM=","title":"Bot Sandbox","type":"group"}]}
```

Which change permits the intended workflow while retaining the bot identity? (Choose one.)

A. Set a large `max` value on `GET /v1/rooms` to include rooms beyond the bot’s memberships.
B. Reuse the human member’s bearer token on the job and keep reporting the sender as the bot.
C. Have an authorized space member add the bot to Deployments, then verify its membership and use the bot token and the approved room ID.
D. Keep the bot outside the space and set `roomId` directly on every post.

---

