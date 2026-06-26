# Deploy on HP Local ESXi Ubuntu Server

This guide is for an Ubuntu VM running on HP Local ESXi.

## 1. Install Docker

```bash
sudo apt update
sudo apt install -y ca-certificates curl git
sudo install -m 0755 -d /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo tee /etc/apt/keyrings/docker.asc >/dev/null
sudo chmod a+r /etc/apt/keyrings/docker.asc
. /etc/os-release
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu $VERSION_CODENAME stable" | sudo tee /etc/apt/sources.list.d/docker.list >/dev/null
sudo apt update
sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
sudo usermod -aG docker $USER
```

Log out and log back in, then verify:

```bash
docker --version
docker compose version
```

## 2. Deploy the website

```bash
git clone https://github.com/<your-org>/mxs-technologies.git
cd mxs-technologies
cp .env.example .env
docker compose up -d --build
```

Open:

```text
http://<ubuntu-vm-ip>/
http://<ubuntu-vm-ip>/api/docs
```

## 3. Persistent data

Docker volumes are created automatically:

```text
mxs_data      -> SQLite database
mxs_uploads   -> uploaded engineering/customer files
```

Backup:

```bash
mkdir -p ~/mxs-backup
sudo docker run --rm -v mxs-technologies-v4_mxs_data:/data -v ~/mxs-backup:/backup alpine tar czf /backup/mxs_data.tar.gz -C /data .
sudo docker run --rm -v mxs-technologies-v4_mxs_uploads:/uploads -v ~/mxs-backup:/backup alpine tar czf /backup/mxs_uploads.tar.gz -C /uploads .
```

## 4. Update deployment

```bash
git pull
docker compose up -d --build
```

## 5. Logs

```bash
docker compose logs -f backend
docker compose logs -f frontend
```
