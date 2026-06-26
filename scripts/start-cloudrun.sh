#!/usr/bin/env sh
set -eu

PORT="${PORT:-8080}"
mkdir -p "${DATA_DIR:-/app/data}" "${UPLOAD_DIR:-/app/uploads}"

cat > /etc/nginx/conf.d/default.conf <<NGINX
server {
    listen ${PORT};
    server_name _;
    root /usr/share/nginx/html;
    index index.html;
    client_max_body_size 200M;

    location /api/ {
        proxy_pass http://127.0.0.1:8000/api/;
        proxy_http_version 1.1;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
    }

    location / {
        try_files \$uri \$uri/ /index.html;
    }
}
NGINX

uvicorn main:app --host 0.0.0.0 --port 8000 &
exec nginx -g 'daemon off;'
