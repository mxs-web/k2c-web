# Deploy on GCP Cloud Run

Cloud Run config is included for demo/MVP deployment.

Important: SQLite and uploaded files inside a Cloud Run container are ephemeral. For production, use Cloud SQL and Cloud Storage.

## Setup

```bash
gcloud services enable run.googleapis.com cloudbuild.googleapis.com artifactregistry.googleapis.com

gcloud artifacts repositories create mxs-technologies \
  --repository-format=docker \
  --location=asia-south1
```

## Deploy

```bash
gcloud builds submit --config gcp/cloudbuild.yaml \
  --substitutions=_REGION=asia-south1,_SERVICE=mxs-technologies
```

## Custom domain

```bash
gcloud run domain-mappings create \
  --service mxs-technologies \
  --domain mxs-technologies.com \
  --region asia-south1
```

Then add the DNS records shown by GCP.
