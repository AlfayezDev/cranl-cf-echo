FROM python:3.12-alpine
RUN apk add --no-cache ca-certificates wget \
 && wget -q https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64 -O /usr/local/bin/cloudflared \
 && chmod +x /usr/local/bin/cloudflared
WORKDIR /app
COPY echo.py start.sh /app/
RUN chmod +x /app/start.sh
EXPOSE 8080
CMD ["/app/start.sh"]
