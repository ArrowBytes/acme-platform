# Acme Platform

**A mixed monorepo: React web app and shared schemas in npm workspaces, plus Python ML and worker services.**

![Node.js](https://img.shields.io/badge/npm_workspaces-CB3837?style=flat-square&logo=npm&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB)
![Vite](https://img.shields.io/badge/Vite-646CFF?style=flat-square&logo=vite&logoColor=white)
![Python](https://img.shields.io/badge/Python_3.11+-3776AB?style=flat-square&logo=python&logoColor=white)
![Docker](https://img.shields.io/badge/Docker_Compose-2496ED?style=flat-square&logo=docker&logoColor=white)

---

## Overview

One repository, four parts: a Vite and React front end, a shared Zod schema package, a Flask ML API and a Celery worker.

## Features

- **`packages/web`:** React app built with Vite.
- **`packages/shared`:** Zod schemas shared across packages.
- **`services/ml-api`:** Flask API serving a scikit-learn model.
- **`services/worker`:** Celery tasks backed by Redis.
- **Turborepo** and **Prettier** at the root.

## Tech stack

| Layer | Technology |
|---|---|
| Monorepo | npm workspaces, Turborepo |
| Front end | React, Vite, axios |
| Shared | Zod |
| ML API | Flask, scikit-learn, NumPy, joblib |
| Worker | Celery, Redis, Poetry |
| Infra | Docker Compose, Postgres, Redis |

## Getting started

### Prerequisites

- Node.js 20+
- Python 3.11+

### Web and shared packages

```bash
git clone https://github.com/ArrowBytes/acme-platform.git
cd acme-platform
npm install
npm run build
npm run dev --workspace @acme/web
```

### ML API

```bash
cd services/ml-api
pip install -r requirements.txt
python app.py
```

### Worker

```bash
cd services/worker
poetry install
poetry run celery -A worker.tasks worker
```

## Project structure

```
packages/web/        React + Vite front end
packages/shared/     shared Zod schemas
services/ml-api/     Flask ML service
services/worker/     Celery worker (Poetry)
docker-compose.yml   service definitions
```

---

<sub>Built by <a href="https://github.com/ArrowBytes">Pramath Ram</a> · <a href="https://linkedin.com/in/pramathram">LinkedIn</a> · <a href="mailto:rampramath@gmail.com">Email</a></sub>
