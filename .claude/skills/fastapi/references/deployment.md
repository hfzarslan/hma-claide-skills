# Deployment Guide

## Docker Deployment

### Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### docker-compose.yml

```yaml
version: '3.8'

services:
  api:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/appdb
    depends_on:
      - db
    volumes:
      - .:/app

  db:
    image: postgres:15-alpine
    environment:
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=pass
      - POSTGRES_DB=appdb
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
```

**Run:**
```bash
docker-compose up --build
```

## Cloud Platforms

### AWS (Elastic Beanstalk)

**Install EB CLI:**
```bash
pip install awsebcli
```

**Initialize:**
```bash
eb init -p python-3.11 my-app
eb create my-env
```

**Deploy:**
```bash
eb deploy
```

**Procfile:**
```
web: uvicorn main:app --host 0.0.0.0 --port 8000
```

### Google Cloud Platform (Cloud Run)

**Build image:**
```bash
gcloud builds submit --tag gcr.io/PROJECT-ID/fastapi-app
```

**Deploy:**
```bash
gcloud run deploy --image gcr.io/PROJECT-ID/fastapi-app --platform managed
```

### Heroku

**Procfile:**
```
web: uvicorn main:app --host 0.0.0.0 --port $PORT
```

**Deploy:**
```bash
git push heroku main
```

### Railway/Render

**railway.json or render.yaml:**
```yaml
services:
  - type: web
    name: fastapi-app
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: uvicorn main:app --host 0.0.0.0 --port $PORT
```

## VPS Deployment (Ubuntu)

### Setup

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python
sudo apt install python3-pip python3-venv nginx -y

# Clone repo
git clone https://github.com/user/repo.git
cd repo

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Systemd Service

**/etc/systemd/system/fastapi.service:**
```ini
[Unit]
Description=FastAPI Application
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/app
Environment="PATH=/home/ubuntu/app/venv/bin"
ExecStart=/home/ubuntu/app/venv/bin/uvicorn main:app --host 127.0.0.1 --port 8000

[Install]
WantedBy=multi-user.target
```

**Enable and start:**
```bash
sudo systemctl enable fastapi
sudo systemctl start fastapi
```

### Nginx Configuration

**/etc/nginx/sites-available/fastapi:**
```nginx
server {
    listen 80;
    server_name yourdomain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

**Enable site:**
```bash
sudo ln -s /etc/nginx/sites-available/fastapi /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### SSL with Let's Encrypt

```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d yourdomain.com
```

## Production Best Practices

**Use Gunicorn with Uvicorn workers:**
```bash
pip install gunicorn
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker
```

**Environment variables:**
- Never commit .env files
- Use secrets management (AWS Secrets Manager, Google Secret Manager)
- Set DEBUG=False in production

**Monitoring:**
- Use services like Sentry for error tracking
- Set up logging with structlog or loguru
- Monitor with Prometheus + Grafana

**Security:**
- Enable HTTPS only
- Set proper CORS origins
- Use rate limiting (slowapi)
- Keep dependencies updated
