# Closed-book review batch 06

Four existing canonical items; illustrative exhibits. Choose one per item.

## Z048

Refer to the exhibit. Python 3.12, Requests 2.32. The client is authorized only for https://controller.example:443. Redirects are disabled and token forwarding to any other origin is forbidden. The response body is untrusted.

```python
import requests

url = "https://controller.example/api/devices"
while url:
    r = requests.get(url, headers={"Authorization": f"Bearer {token}"},
                     timeout=5, allow_redirects=False)
    r.raise_for_status()
    page = r.json()
    process(page["results"])
    url = page["next"]

# Example page["next"]:
# https://controller.example.attacker.example/api/devices?page=2
```

Which guard prevents the next request from disclosing the credential while allowing valid same-origin pagination? (Choose one.)

A. Require url.startswith('https://controller.example').

B. Resolve relative links against the current response URL, parse the destination, reject userinfo, and verify HTTPS, normalized host, and effective port against the approved origin before sending each request.

C. Require only the https scheme.

D. Check that the response contains a nonempty results array.

---

## Z051

Refer to the exhibit. Git 2.43. Local feature branch, no push and no uncommitted changes. The last commit modifies only vlans.yml. The engineer wants to amend the contents before creating a replacement commit, retaining the changes staged.

```text
$ git log --oneline -2
a120001 (HEAD -> vlan-intent) add VLAN 210
a120000 baseline
$ git status --short
# no output
$ git show --stat HEAD
 vlans.yml | 2 ++
```

Which command moves HEAD to the baseline while leaving the last commit's changes staged? (Choose one.)

A. git reset --soft HEAD~1

B. git reset --mixed HEAD~1

C. git reset --hard HEAD~1

D. git revert --no-edit HEAD

---

## Z052

Refer to the exhibit. Git 2.43. Main has already been pushed and colleagues have based work on it. The tip introduces an incorrect VLAN intent. No later commit depends on that change. The team prohibits rewriting shared history.

```text
$ git log --oneline -2
b120001 (HEAD -> main, origin/main) change voice VLAN to 999
b120000 approved voice VLAN 30
$ git status --short
# no output
```

Which action restores the prior intent while preserving the shared commit history? (Choose one.)

A. git reset --hard HEAD~1; git push --force

B. git reset --soft HEAD~1; git push

C. git revert --no-edit b120001; review and push the new commit

D. git checkout b120000; git push origin main

---

## Z053

Refer to the exhibit. Docker Compose v2.30. The API exits if Redis is not ready at startup. Both services use the default Compose network. Redis can take several seconds to accept commands; the redis image includes redis-cli.

```yaml
services:
  cache:
    image: redis:7.4-alpine
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 2s
      timeout: 1s
      retries: 15
  api:
    image: lab-api:1.0
    environment:
      REDIS_HOST: cache
    depends_on:
      - cache
```

Which replacement of the API depends_on field requires Compose to wait for the cache health check before starting the API? (Choose one.)

A. depends_on: {cache: {condition: service_started}}

B. depends_on: {cache: {condition: service_healthy}}

C. depends_on: {cache: {condition: service_completed_successfully}}

D. Remove depends_on and add restart: unless-stopped to cache.
