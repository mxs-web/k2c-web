#!/usr/bin/env bash
set -euo pipefail

BACKUP_DIR="${1:?Usage: scripts/restore-volumes.sh /path/to/backup-dir}"

docker compose down

docker run --rm -v mxs-technologies-v4_mxs_data:/data -v "$BACKUP_DIR:/backup" alpine sh -c 'rm -rf /data/* && tar xzf /backup/mxs_data.tar.gz -C /data'
docker run --rm -v mxs-technologies-v4_mxs_uploads:/uploads -v "$BACKUP_DIR:/backup" alpine sh -c 'rm -rf /uploads/* && tar xzf /backup/mxs_uploads.tar.gz -C /uploads'

docker compose up -d
