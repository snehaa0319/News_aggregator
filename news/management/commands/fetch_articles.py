from django.core.management.base import BaseCommand
from django.utils import timezone
from news.models import Source, Article, Topic
from news_aggregator import settings
from datetime import datetime
from django.core.management import CommandError

 
import importlib

try:
    feedparser = importlib.import_module('feedparser')
except Exception:
    feedparser = None

try:
    vader_mod = importlib.import_module('vaderSentiment.vaderSentiment')
    SentimentIntensityAnalyzer = getattr(vader_mod, 'SentimentIntensityAnalyzer')
except Exception:
    
    class SentimentIntensityAnalyzer:
        def polarity_scores(self, text):
            return {'compound': 0.0}


analyzer = SentimentIntensityAnalyzer()


def parse_datetime(entry):
    if hasattr(entry, 'published_parsed') and entry.published_parsed:
        try:
            
            return datetime(*entry.published_parsed[:6], tzinfo=datetime.timezone.utc)
        except Exception:
            return None
    return None


class Command(BaseCommand):
    help = 'Fetch articles from RSS feeds in Source model or DEFAULT_RSS_SOURCES'

    def handle(self, *args, **options):
        
        if feedparser is None:
            raise CommandError('feedparser package is not installed. Run `pip install -r requirements.txt`')
        sources = list(Source.objects.all())
        if not sources:
            
            for name, url in settings.DEFAULT_RSS_SOURCES:
                s = Source.objects.create(name=name, rss_url=url)
                sources.append(s)

        added = 0
        for src in sources:
            self.stdout.write(f'Fetching {src.name} -> {src.rss_url}')
            feed = feedparser.parse(src.rss_url)
            for entry in feed.entries:
                url = entry.get('link') or entry.get('id')
                if not url:
                    continue
                if Article.objects.filter(url=url).exists():
                    continue
                title = entry.get('title', 'No title')
                summary = entry.get('summary', '')
                content = ''
                if 'content' in entry and len(entry.content) > 0:
                    content = entry.content[0].value
                published = parse_datetime(entry)

                
                topic = None
                text_for_topic = ((title or '') + ' ' + (summary or '') + ' ' + (content or '')).lower()
                
                keyword_topics = {
                    'politics': ['election', 'president', 'government', 'minister', 'parliament', 'king'],
                    'technology': ['tech', 'technology', 'ai', 'artificial intelligence', 'google', 'microsoft'],
                    'sports': ['football', 'soccer', 'tennis', 'cricket', 'rugby', 'olympic'],
                    'business': ['market', 'stocks', 'economy', 'business', 'company', 'deal'],
                    'health': ['health', 'covid', 'disease', 'hospital', 'doctor', 'medical'],
                    'entertainment': ['movie', 'film', 'music', 'celebrity', 'tv', 'theatre'],
                    'environment': ['climate', 'flood', 'earthquake', 'environment', 'wildfire'],
                }
                for tname, keys in keyword_topics.items():
                    if any(k in text_for_topic for k in keys):
                        topic, _ = Topic.objects.get_or_create(name=tname.title())
                        break

                text_for_sentiment = (title or '') + '\n' + (summary or '') + '\n' + (content or '')
                vs = analyzer.polarity_scores(text_for_sentiment)
                sentiment = vs.get('compound')

                article = Article.objects.create(
                    title=title,
                    url=url,
                    published=published,
                    summary=summary,
                    content=content,
                    source=src,
                    sentiment=sentiment,
                    topic=topic,
                )
                added += 1
                self.stdout.write(f'  + {title[:80]}')

        self.stdout.write(self.style.SUCCESS(f'Added {added} articles'))
