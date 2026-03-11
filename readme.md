# HomeScore 🏡

Seacoast NH house hunting tracker. Flask PWA, runs on your Pi.

## Local Setup (Mac)

```bash
cd homescore
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open http://localhost:5086

## Deploy to Pi

```bash
# From your Mac
scp -r homescore/ pi@192.168.86.111:/home/pi/homescore

# SSH into Pi
ssh pi@192.168.86.111
cd homescore
pip3 install -r requirements.txt --break-system-packages
python3 app.py
```

## Portainer Setup

Create a new container in Portainer:
- Image: python:3.11-slim
- Port: 5086:5086
- Volume: /home/pi/homescore:/app
- Command: bash -c "pip install flask && python /app/app.py"

Or use the docker-compose.yml below.

## Docker Compose (optional)

```yaml
version: '3'
services:
  homescore:
    image: python:3.11-slim
    container_name: homescore
    working_dir: /app
    volumes:
      - /home/pi/homescore:/app
    ports:
      - "5086:5086"
    command: bash -c "pip install flask --quiet && python app.py"
    restart: unless-stopped
```

## Tailscale Access

Once running on Pi, access from anywhere via:
http://100.127.202.119:5086

Add to home screen on iPhone for PWA install.

## PWA Icons

You need two icon files for full PWA support:
- static/icons/icon-192.png (192x192)
- static/icons/icon-512.png (512x512)

Simple house emoji on dark background works fine.
Generate at: https://favicon.io/emoji-favicons/house

## Scoring Guide

Each criterion scored 1-10, max total 50:
- 40-50: 🔥 Strong contender
- 35-39: ✅ Worth pursuing  
- 25-34: 🤔 Has potential
- <25:   ⚠️ Significant concerns