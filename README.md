# Love Calculator

**Docker Hub repository:** https://hub.docker.com/r/erikansammy/love-calculator

## What the application does

You type two names and the app shows a "love score" from 0 to 100%. The same two
names always get the same score. Every result is saved in a database, and the
last 10 are listed on the page.

It is built with Python (Flask) and PostgreSQL.

## How to build and run it

You need Docker Desktop installed and running.

```bash
docker compose build
docker compose up -d
```

Then open <http://localhost:5000> in your browser.

## How the Docker volume works

A container's own files are lost when the container is removed. To keep the
results, `compose.yaml` creates a named volume called `db-data` and attaches it
to `/var/lib/postgresql/data`, the folder where PostgreSQL stores its data.

The volume lives outside the container, so the results are still there after:

```bash
docker compose down
docker compose up -d
```

`docker compose down -v` removes the volume as well, which deletes the results.

## How the containers communicate

Both containers join a private network called `app-network`. On that network,
Docker lets a container find another one by its service name, so the web app
connects to the database at the address `db:5432`.

Only the web app is opened to your computer (port 5000). The database has no
published port, so it can only be reached from inside the network.

## Starting the application with Docker Compose

`compose.yaml` defines two services:

| Service | What it is | Purpose |
|---------|------------|---------|
| `web` | The Flask app, built from the `Dockerfile` | Shows the page and calculates scores |
| `db` | PostgreSQL 16 | Stores the results |

`web` waits until `db` reports that it is healthy before it starts.

| Task | Command |
|------|---------|
| Start | `docker compose up -d` |
| See running containers | `docker compose ps` |
| Read the logs | `docker compose logs` |
| Stop | `docker compose down` |

## Screenshots

### Application build
![Application build](screenshots/docker-build.png)

### Docker images
![Docker images](screenshots/docker-images.png)

### Docker Hub repository
![Docker Hub repository](screenshots/dockerhub-repository.png)

### Docker Compose images and running containers
![Docker Compose](screenshots/docker-compose.png)

### Docker volume
![Docker volume](screenshots/docker-volumes.png)

### Docker network
![Docker network](screenshots/docker-network.png)
