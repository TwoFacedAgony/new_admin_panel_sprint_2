#!/bin/sh
set -e

host="${BACKEND_HOST:-service}"
port="${BACKEND_PORT:-8000}"
deadline=$(( $(date +%s) + 90 ))

while [ "$(date +%s)" -lt "$deadline" ]; do
    if command -v bash >/dev/null 2>&1; then
        if bash -c "echo > /dev/tcp/${host}/${port}" 2>/dev/null; then
            exec nginx -g 'daemon off;'
        fi
    elif nc -z "$host" "$port" 2>/dev/null; then
        exec nginx -g 'daemon off;'
    fi
    sleep 1
done

echo "Backend ${host}:${port} is not ready" >&2
exit 1
