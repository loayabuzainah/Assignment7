# INFS3203 — Docker Demo App

A minimal Node.js HTTP server used for the first Docker lecture demo.

## Files

| File | Purpose |
|------|---------|
| `index.js` | Simple HTTP server that replies on port 3000 |
| `package.json` | Node.js project manifest |
| `Dockerfile` | Instructions to build the container image |

## Quick Start

```bash
# Build the image
docker build -t my-node-app .

# Run the container (detached, port-mapped)
docker run -d -p 3000:3000 --name my-app my-node-app

# Test it
curl http://localhost:3000

# See running containers
docker ps

# View logs
docker logs my-app

# Open a shell inside the container
docker exec -it my-app sh

# Stop and remove
docker stop my-app && docker rm my-app
```

## Demo Errors to Reproduce

### Port conflict
Run the container twice without stopping the first — shows `port is already allocated`.

### Missing module
Add `const express = require('express');` to `index.js` without adding it to `package.json`, rebuild and run — then diagnose with `docker logs`.
