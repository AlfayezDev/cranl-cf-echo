#!/bin/sh
python3 /app/echo.py &
exec /usr/local/bin/cloudflared tunnel --no-autoupdate run --token "$CF_TUNNEL_TOKEN"
