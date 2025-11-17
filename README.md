````markdown
Personalized News Aggregator

This is a minimal Django project that aggregates news from RSS/ATOM feeds, computes sentiment using VADER, and lets users filter articles by topic, source, and sentiment.

Quick start

1. Create a virtualenv and install dependencies:

```powershell
python -m venv .venv; .\\.venv\\Scripts\\Activate.ps1; pip install -r requirements.txt
```

2. Run migrations and create a superuser:

```powershell
python manage.py migrate; python manage.py createsuperuser
```

3. Add Sources (RSS feed URLs) in the admin or via fixtures.

4. Fetch articles (management command):

```powershell
python manage.py fetch_articles
```

5. Run the dev server:

```powershell
python manage.py runserver
```

Then open http://127.0.0.1:8000/ to view the article list. Use queryparams ?topic=&source=&sentiment=positive|neutral|negative to filter.

Production notes & deployment
----------------------------

Security
- Always set a strong secret key in production. Do NOT use the default in `news_aggregator/settings.py`.
	- Set the environment variable `DJANGO_SECRET` and use `news_aggregator/settings_production.py`.
	- Example `.env.example` is provided at the project root.

Running in production
- Example (Linux):

```bash
python -m venv .venv; source .venv/bin/activate; pip install -r requirements.txt

export DJANGO_SECRET='a-long-random-secret'
export DJANGO_ALLOWED_HOSTS='example.com,127.0.0.1'

python manage.py migrate
python manage.py collectstatic --noinput

pip install gunicorn
gunicorn news_aggregator.wsgi:application --bind 0.0.0.0:8000 --workers 3
```

On Windows, the `Procfile` included uses the venv python to run the development server. For production on Windows, configure IIS/ASGI servers appropriately.

Background jobs / fetching
- The `fetch_articles` management command imports RSS feeds and should be run periodically to refresh articles.
	- Linux: add a cron job like `*/15 * * * * /path/to/.venv/bin/python /path/to/manage.py fetch_articles`
	- Windows: use Task Scheduler to run `python manage.py fetch_articles` on a schedule.

Tests & CI
- Run tests locally with:

```powershell
.\\.venv\\Scripts\\python.exe manage.py test
```

Notes & next steps
- Topic assignment is a simple keyword-based heuristic in `fetch_articles`; for better accuracy consider a small classifier or external NLP service.
- For production you should also configure logging, HTTPS (TLS), a robust database (Postgres), and caching (Redis) if needed.


````

