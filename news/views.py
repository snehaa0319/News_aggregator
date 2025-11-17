from django.shortcuts import render
from django.db.models import Max
from .models import Article, Topic, Source


def article_list(request):
    qs = Article.objects.select_related('source', 'topic').order_by('-published')

    topic = request.GET.get('topic')
    source = request.GET.get('source')
    sentiment = request.GET.get('sentiment')

    if topic:
        qs = qs.filter(topic__name__iexact=topic)
    if source:
        qs = qs.filter(source__name__iexact=source)
    if sentiment:
        if sentiment == 'positive':
            qs = qs.filter(sentiment__gte=0.05)
        elif sentiment == 'negative':
            qs = qs.filter(sentiment__lte=-0.05)
        elif sentiment == 'neutral':
            qs = qs.filter(sentiment__gt=-0.05, sentiment__lt=0.05)

    topics = Topic.objects.all()
    sources = Source.objects.all()

    
    last_updated = Article.objects.aggregate(last=Max('published'))['last']

    return render(request, 'news/article_list.html', {
        'articles': qs,
        'topics': topics,
        'sources': sources,
        'last_updated': last_updated,
    })
