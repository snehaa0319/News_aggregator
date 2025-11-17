from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class Source(models.Model):
    name = models.CharField(max_length=200)
    rss_url = models.URLField()

    def __str__(self):
        return self.name


class Topic(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Article(models.Model):
    title = models.CharField(max_length=500)
    url = models.URLField(unique=True)
    published = models.DateTimeField(null=True, blank=True)
    summary = models.TextField(blank=True)
    content = models.TextField(blank=True)
    source = models.ForeignKey(Source, on_delete=models.SET_NULL, null=True, blank=True)
    topic = models.ForeignKey(Topic, on_delete=models.SET_NULL, null=True, blank=True)
    sentiment = models.FloatField(null=True, blank=True)

    def sentiment_label(self):
        if self.sentiment is None:
            return 'unknown'
        if self.sentiment >= 0.05:
            return 'positive'
        if self.sentiment <= -0.05:
            return 'negative'
        return 'neutral'

    def __str__(self):
        return self.title


