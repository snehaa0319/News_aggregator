from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.core.management import call_command
from .models import Source, Article, Topic
import io


class FetchCommandTest(TestCase):
    def test_fetch_creates_sources_and_articles(self):
        out = io.StringIO()
        call_command('fetch_articles', stdout=out)
        output = out.getvalue()
        self.assertTrue(Source.objects.exists())
        self.assertIn('Added', output)


class SimpleViewTest(TestCase):
    def setUp(self):
        s1 = Source.objects.create(name='TestSource', rss_url='http://example.com/rss')
        t1 = Topic.objects.create(name='Politics')
        Article.objects.create(title='Election result', url='http://a/1', source=s1, topic=t1, sentiment=0.2)
        Article.objects.create(title='Sports day', url='http://a/2', source=s1, sentiment=-0.2)
        self.client = Client()

    def test_homepage_returns_200(self):
        resp = self.client.get('/')
        self.assertEqual(resp.status_code, 200)
