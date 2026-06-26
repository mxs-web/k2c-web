# GCP Deployment

## Option A — Recommended for SQLite: GCP Compute Engine VM

SQLite needs persistent disk storage. For production with SQLite, use a small Ubuntu VM and deploy using `docker compose`.

```bash
git clone https://github.com/<your-org>/mxs-technologies.git
cd mxs-technologies
cp .env.example .env
docker compose up -d --build
```

Open ports 80 and 443 in GCP firewall. Use Nginx Proxy Manager, Caddy, or Certbot for HTTPS.

## Option B — Cloud Run Demo / MVP

Cloud Run works, but the bundled SQLite database and uploads are not durable unless you attach persistent storage or migrate later to Cloud SQL/object storage.

One-time setup:

```bash
gcloud services enable run.googleapis.com cloudbuild.googleapis.com artifactregistry.googleapis.com

gcloud artifacts repositories create mxs-technologies \
  --repository-format=docker \
  --location=asia-south1 \
  --description="MXS Technologies containers"
```

Deploy:

```bash
gcloud builds submit --config gcp/cloudbuild.yaml \
  --substitutions=_REGION=asia-south1,_SERVICE=mxs-technologies
```

For production on Cloud Run, replace SQLite with Cloud SQL PostgreSQL/MySQL and move uploads to Cloud Storage.
