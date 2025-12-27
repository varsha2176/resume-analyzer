# 🚀 Deployment Guide

Complete guide to deploying the AI Resume Analyzer to production.

## 📋 Pre-Deployment Checklist

- [ ] All tests passing
- [ ] Environment variables configured
- [ ] Database backup taken
- [ ] Production database created
- [ ] Security review completed
- [ ] Performance testing done

## 🖥️ Backend Deployment

### Option 1: Heroku

#### Prerequisites
- Heroku account
- Heroku CLI installed

#### Steps

1. **Create Heroku App**
```bash
heroku create resume-analyzer-api
```

2. **Add PostgreSQL**
```bash
heroku addons:create heroku-postgresql:hobby-dev
```

3. **Set Environment Variables**
```bash
heroku config:set SECRET_KEY=your-production-secret-key
heroku config:set DEBUG=False
heroku config:set CORS_ORIGINS=https://your-frontend-domain.com
```

4. **Create Procfile**
```
web: gunicorn run:app --timeout 120
```

5. **Create runtime.txt**
```
python-3.9.16
```

6. **Deploy**
```bash
git push heroku main
```

7. **Initialize Database**
```bash
heroku run python
>>> from app.models import init_db
>>> init_db()
```

### Option 2: Railway

1. **Connect GitHub Repository**
   - Go to railway.app
   - Click "New Project" → "Deploy from GitHub"
   - Select your repository

2. **Configure Environment**
   - Add PostgreSQL service
   - Set environment variables
   - Configure build settings

3. **Deploy**
   - Railway auto-deploys on git push

### Option 3: DigitalOcean App Platform

1. **Create App**
```bash
doctl apps create --spec app.yaml
```

2. **app.yaml Configuration**
```yaml
name: resume-analyzer
services:
- name: api
  github:
    repo: your-username/resume-analyzer
    branch: main
  build_command: pip install -r requirements.txt
  run_command: gunicorn run:app
  envs:
  - key: SECRET_KEY
    value: ${SECRET_KEY}
  - key: DATABASE_URL
    value: ${db.DATABASE_URL}
databases:
- name: db
  engine: PG
  version: "12"
```

## 🌐 Frontend Deployment

### Option 1: Netlify

1. **Build Configuration**
```toml
# netlify.toml
[build]
  command = "npm run build"
  publish = "dist"

[[redirects]]
  from = "/*"
  to = "/index.html"
  status = 200
```

2. **Deploy**
```bash
# Install Netlify CLI
npm install -g netlify-cli

# Deploy
cd frontend
npm run build
netlify deploy --prod
```

3. **Environment Variables**
   - Add in Netlify dashboard under Site Settings → Environment Variables

### Option 2: Vercel

1. **Install Vercel CLI**
```bash
npm install -g vercel
```

2. **Deploy**
```bash
cd frontend
vercel --prod
```

3. **vercel.json Configuration**
```json
{
  "rewrites": [
    { "source": "/(.*)", "destination": "/" }
  ]
}
```

### Option 3: AWS S3 + CloudFront

1. **Build Frontend**
```bash
cd frontend
npm run build
```

2. **Upload to S3**
```bash
aws s3 sync dist/ s3://your-bucket-name --delete
```

3. **Configure CloudFront**
   - Create distribution
   - Point to S3 bucket
   - Enable HTTPS
   - Configure error pages

## 🗄️ Database Migration

### PostgreSQL Production Setup

1. **Create Production Database**
```bash
psql -U postgres
CREATE DATABASE resume_db_prod;
\q
```

2. **Run Migrations**
```bash
psql -U postgres -d resume_db_prod -f database/init_db.sql
```

3. **Backup Strategy**
```bash
# Daily backup cron job
0 2 * * * pg_dump resume_db_prod > /backup/resume_db_$(date +\%Y\%m\%d).sql
```

## 🔒 Security Hardening

### Backend Security

1. **Update requirements.txt**
```bash
pip install --upgrade pip
pip list --outdated
```

2. **Configure HTTPS**
```python
# Force HTTPS in production
if not app.debug:
    @app.before_request
    def before_request():
        if request.url.startswith('http://'):
            url = request.url.replace('http://', 'https://', 1)
            return redirect(url, code=301)
```

3. **Rate Limiting**
```python
from flask_limiter import Limiter

limiter = Limiter(app, key_func=lambda: request.remote_addr)

@app.route('/api/upload-resume')
@limiter.limit("10 per hour")
def upload():
    pass
```

4. **Input Validation**
```python
from werkzeug.utils import secure_filename

filename = secure_filename(file.filename)
```

### Frontend Security

1. **Content Security Policy**
```html

```

2. **Environment Variables**
```javascript
// Use environment variables for API URLs
const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000';
```

## 📊 Monitoring & Logging

### Application Monitoring

1. **Install Sentry**
```bash
pip install sentry-sdk[flask]
```

2. **Configure**
```python
import sentry_sdk
from sentry_sdk.integrations.flask import FlaskIntegration

sentry_sdk.init(
    dsn="your-sentry-dsn",
    integrations=[FlaskIntegration()],
    traces_sample_rate=1.0
)
```

### Logging

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    ]
)
```

## ⚡ Performance Optimization

### Backend Optimization

1. **Caching**
```python
from flask_caching import Cache

cache = Cache(app, config={'CACHE_TYPE': 'redis'})

@app.route('/api/dashboard/stats')
@cache.cached(timeout=300)
def dashboard():
    pass
```

2. **Database Indexing**
```sql
CREATE INDEX idx_resumes_created ON resumes(created_at DESC);
CREATE INDEX idx_matches_score ON matches(overall_score DESC);
```

3. **Connection Pooling**
```python
engine = create_engine(
    DATABASE_URL,
    pool_size=10,
    max_overflow=20
)
```

### Frontend Optimization

1. **Code Splitting**
```javascript
const Dashboard = lazy(() => import('./components/Dashboard'));
```

2. **Image Optimization**
```bash
npm install --save-dev vite-plugin-imagemin
```

3. **Bundle Analysis**
```bash
npm run build -- --mode analyze
```

## 🔄 CI/CD Pipeline

### GitHub Actions

Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy

on:
  push:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - name: Run tests
      run: |
        pip install -r requirements.txt
        python -m pytest tests/

  deploy-backend:
    needs: test
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - name: Deploy to Heroku
      env:
        HEROKU_API_KEY: ${{ secrets.HEROKU_API_KEY }}
      run: |
        git push https://heroku:$HEROKU_API_KEY@git.heroku.com/your-app.git main

  deploy-frontend:
    needs: test
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - name: Deploy to Netlify
      env:
        NETLIFY_AUTH_TOKEN: ${{ secrets.NETLIFY_AUTH_TOKEN }}
      run: |
        cd frontend
        npm install
        npm run build
        netlify deploy --prod --dir=dist
```

## 🧪 Production Testing

### Health Checks

```python
@app.route('/health')
def health():
    try:
        # Check database connection
        db.session.execute('SELECT 1')
        return {'status': 'healthy', 'database': 'connected'}, 200
    except:
        return {'status': 'unhealthy'}, 503
```

### Load Testing

```bash
# Using Apache Bench
ab -n 1000 -c 10 https://your-api.com/api/resumes

# Using artillery
artillery quick --count 10 --num 100 https://your-api.com/
```

## 📱 Domain Configuration

### Custom Domain Setup

1. **Configure DNS**
```
A Record: @ -> Your_Server_IP
CNAME: www -> your-app.herokuapp.com
```

2. **SSL Certificate**
```bash
# Let's Encrypt with Certbot
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com
```

## 🔍 Troubleshooting

### Common Issues

**Issue**: Database connection fails
**Solution**: Check DATABASE_URL environment variable

**Issue**: CORS errors
**Solution**: Verify CORS_ORIGINS includes frontend domain

**Issue**: File upload fails
**Solution**: Check MAX_FILE_SIZE and server upload limits

**Issue**: Slow API responses
**Solution**: Enable caching and database indexing

## 📞 Support

For deployment issues:
- Check logs: `heroku logs --tail`
- Review monitoring: Sentry dashboard
- Contact: devops@yourdomain.com

---

**Deployment Checklist Complete! 🎉**