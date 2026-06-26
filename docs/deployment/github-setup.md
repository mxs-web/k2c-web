# GitHub Setup

## Initial push

```bash
git init
git add .
git commit -m "Initial MXS Technologies consultancy portal"
git branch -M main
git remote add origin https://github.com/<your-org>/mxs-technologies.git
git push -u origin main
```

## CI included

`.github/workflows/ci.yml` checks:

```text
Backend imports successfully
Frontend builds successfully
Docker Compose config is valid
```

## Recommended GitHub secrets for future deployment automation

```text
GCP_PROJECT_ID
GCP_REGION
GCP_SERVICE_ACCOUNT_KEY
DOCKERHUB_USERNAME
DOCKERHUB_TOKEN
```
