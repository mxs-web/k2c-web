#!/usr/bin/env bash
set -euo pipefail

BACKUP_DIR="${1:-$HOME/mxs-technologies-backup-$(date +%Y%m%d-%H%M%S)}"
mkdir -p "$BACKUP_DIR"

docker run --rm -v mxs-technologies-v4_mxs_data:/data -v "$BACKUP_DIR:/backup" alpine tar czf /backup/mxs_data.tar.gz -C /data .
docker run --rm -v mxs-technologies-v4_mxs_uploads:/uploads -v "$BACKUP_DIR:/backup" alpine tar czf /backup/mxs_uploads.tar.gz -C /uploads .

echo "Backup saved to: $BACKUP_DIR"
