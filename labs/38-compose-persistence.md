# Lab 38 — Docker Compose service discovery and persistent state

Objective 2.5. Allow 45 minutes. Prerequisites: isolated Docker host, Compose v2, Python 3.12 container image available, Bash, no credentials. Use a new disposable directory and project name autocor38. Do not use a shared runner.

## Theory
A Compose service is a declaration of containers; the project network provides DNS by service name. localhost inside a container refers to that container, not another service. Named volumes survive container removal; bind mounts expose host files. Legacy links can supply aliases but are unnecessary for normal service discovery. depends_on with service_healthy gates initial startup, not ongoing availability.

## Guided exercise
Save compose.yaml:
```yaml
services:
  inventory:
    image: python:3.12-slim
    command: ["python", "-m", "http.server", "8000", "--directory", "/data"]
    volumes:
      - inventory_data:/data
    networks: [lab]
    healthcheck:
      test: ["CMD", "python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/', timeout=2).close()"]
      interval: 3s
      timeout: 3s
      retries: 10
  client:
    image: python:3.12-slim
    depends_on:
      inventory:
        condition: service_healthy
    networks: [lab]
    volumes:
      - ./client.py:/app/client.py:ro
    command: ["python", "/app/client.py"]
volumes:
  inventory_data:
networks:
  lab:
    internal: true
```
Save client.py:
```python
import json
import urllib.request

with urllib.request.urlopen("http://inventory:8000/devices.json", timeout=5) as response:
    devices = json.load(response)
assert devices == [{"name": "R1", "role": "router"}], devices
print("Inventory verified: R1")
```
Run from the disposable directory:
```bash
docker compose -p autocor38 config
docker compose -p autocor38 pull
docker compose -p autocor38 up -d --wait inventory
docker compose -p autocor38 exec -T inventory python -c 'from pathlib import Path; Path("/data/devices.json").write_text("[{\"name\":\"R1\",\"role\":\"router\"}]")'
docker compose -p autocor38 run --rm client
docker compose -p autocor38 down
docker compose -p autocor38 up -d --wait inventory
docker compose -p autocor38 run --rm client
```
Expected (illustrative, not captured): both client runs print Inventory verified: R1 and exit zero. No host port is published. Inspect docker compose ps and docker network inspect autocor38_lab to confirm network membership. The second successful read demonstrates persistence across container recreation.

## Break/fix
1. Replace inventory with localhost in client.py. Expect connection refused because the client has no HTTP listener. Restore service DNS.
2. Change the URL path to missing.json. Expect HTTP 404, not a DNS failure. Restore the path.
3. Remove the project with docker compose -p autocor38 down -v, then recreate inventory. Expect 404 for devices.json because the named volume was deleted. Reseed the file using the guided command.

## Independent challenge
Give inventory a second DNS name source-of-truth without publishing a host port. Make the client use that name, and prove the volume survives a forced recreation.

## Worked solution
Replace inventory's networks entry with:
```yaml
    networks:
      lab:
        aliases:
          - source-of-truth
```
Change the client URL to http://source-of-truth:8000/devices.json. Run docker compose -p autocor38 up -d --wait --force-recreate inventory followed by docker compose -p autocor38 run --rm client. Expect the same verified output. A legacy links entry such as inventory:source-of-truth on client can also express an alias, but prefer explicit network aliases. Neither creates a host port mapping.

## Cleanup and evidence
Run docker compose -p autocor38 down -v --remove-orphans only for this disposable project. Verify docker volume ls --filter name=autocor38 and docker network ls --filter name=autocor38 show no project resources. Record Compose version, image digest, config output, both successful reads, negative errors and cleanup. Image tag is mutable; record digest before claiming reproducibility. Docker execution has not been captured.

References: https://docs.docker.com/compose/how-tos/networking/ and https://docs.docker.com/reference/compose-file/services/
