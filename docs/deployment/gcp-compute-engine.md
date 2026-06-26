# Deploy on GCP Compute Engine Ubuntu VM

This is the recommended GCP approach while using SQLite because Compute Engine provides persistent disks.

## Create VM

Recommended starter VM:

```text
Region: asia-south1
Machine: e2-small or e2-medium
Boot disk: Ubuntu 24.04 LTS, 30 GB+
Firewall: Allow HTTP and HTTPS
```

## Deploy

SSH into VM:

```bash
git clone https://github.com/<your-org>/mxs-technologies.git
cd mxs-technologies
cp .env.example .env
docker compose up -d --build
```

## Domain mapping

Point `mxs-technologies.com` A record to the VM external IP.

For HTTPS, use either:

```text
Caddy reverse proxy
Nginx + Certbot
Google Cloud Load Balancer
```

Current compose exposes port 80 directly.
