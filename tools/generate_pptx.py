from pptx import Presentation
from pptx.util import Inches, Pt

slides = [
    {
        "title": "Personalized News Aggregator",
        "bullets": [
            "Django-based web app that fetches RSS feeds, classifies topics, and scores sentiment",
            "Minimal, production-light design; tests and migrations included",
            "Server-rendered UI with admin for sources and topics"
        ],
        "notes": "Introduce the project goal and a one-line summary of what it does."
    },
    {
        "title": "Problem & Motivation",
        "bullets": [
            "Information overload — users need relevant, categorized news",
            "Multiple feeds produce duplicates and mixed sentiment",
            "Goal: simple, extensible system to ingest, classify, and present articles"
        ],
        "notes": "Explain why a lightweight aggregator is useful and the target audience."
    },
    {
        "title": "High-level Architecture",
        "bullets": [
            "Django server-rendered app (views + templates)",
            "SQLite database with models: Source, Topic, Article",
            "Management command handles periodic RSS ingestion"
        ],
        "notes": "Walk through the main components and how they interact at a glance."
    },
    {
        "title": "Data Flow",
        "bullets": [
            "Sources (RSS URLs) configured in settings or admin",
            "fetch_articles command reads feeds → normalizes items → saves Articles",
            "Deduplication using article link/guid; topic tagging and sentiment applied"
        ],
        "notes": "Describe ingestion pipeline and how new items become database records."
    },
    {
        "title": "Core Models",
        "bullets": [
            "Source: name and RSS URL",
            "Topic: simple keyword or label used to tag articles",
            "Article: title, link, published date, summary, sentiment score, topics"
        ],
        "notes": "Outline the main schema and why it's minimal yet sufficient."
    },
    {
        "title": "Ingestion: fetch_articles Command",
        "bullets": [
            "Uses feedparser + requests to fetch RSS feeds reliably",
            "Extracts title, link, summary, published date",
            "Calculates sentiment via VADER (with fallback if needed)"
        ],
        "notes": "Explain how the command is run (cron/CI/scheduled task) and where to find it."
    },
    {
        "title": "Topic Classification & Sentiment",
        "bullets": [
            "Topic tagging: keyword-based lightweight approach for fast classification",
            "Sentiment: VADER polarity -> stored as score and mapped to badges",
            "Stored on save so the UI can filter and sort efficiently"
        ],
        "notes": "Point out tradeoff: quick keyword tags vs. heavier ML pipelines."
    },
    {
        "title": "UI & UX",
        "bullets": [
            "Home list view: articles with source, published time, topic badges, sentiment color",
            "Simple CSS and responsive layout served from static files",
            "Admin interface to add/remove sources and topics"
        ],
        "notes": "Show that the site is built for quick scanning and easy admin configuration."
    },
    {
        "title": "Testing & Dev Workflow",
        "bullets": [
            "Small automated tests (fetch command + homepage) included",
            "Typical dev steps: venv, install requirements, makemigrations/migrate, runserver",
            "fetch_articles can be run manually with: manage.py fetch_articles"
        ],
        "notes": "Reassure about basic verification and how to run locally."
    },
    {
        "title": "Next Steps & Deployment Options",
        "bullets": [
            "Improve topic classification (ML, embeddings) and deduplication heuristics",
            "Add user preferences or simple personalization (saved topics)",
            "Production: use Gunicorn/ASGI + PostgreSQL, schedule ingestion with cron/Celery"
        ],
        "notes": "Present roadmap choices and what changes are needed to scale."
    }
]

output_path = "News_Aggregator_Presentation.pptx"

prs = Presentation()

for i, s in enumerate(slides):
    if i == 0:
        title_slide_layout = prs.slide_layouts[0]
        slide = prs.slides.add_slide(title_slide_layout)
        slide.shapes.title.text = s["title"]
        if slide.placeholders:
            try:
                subtitle = slide.placeholders[1]
                subtitle.text = "A lightweight Django news aggregator"
            except Exception:
                pass
    else:
        layout = prs.slide_layouts[1]
        slide = prs.slides.add_slide(layout)
        slide.shapes.title.text = s["title"]
        body = slide.shapes.placeholders[1].text_frame
        body.clear()
        for idx, b in enumerate(s["bullets"]):
            if idx == 0:
                p = body.paragraphs[0]
                p.text = b
            else:
                p = body.add_paragraph()
                p.text = b
            p.level = 0

    # add speaker notes
    notes_slide = slide.notes_slide
    notes_tf = notes_slide.notes_text_frame
    notes_tf.text = s.get("notes", "")

prs.save(output_path)
print(f"Saved presentation to {output_path}")
