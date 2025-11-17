"""Production settings for the News Aggregator.

This file imports the base settings and overrides unsafe defaults.
Set environment variables before deploying (see ../.env.example).
"""
from .settings import *  # noqa: F401,F403
import os

 
DEBUG = False
SECRET_KEY = os.environ.get('DJANGO_SECRET')
if not SECRET_KEY:
    raise RuntimeError('DJANGO_SECRET environment variable must be set in production')

 
ALLOWED_HOSTS = os.environ.get('DJANGO_ALLOWED_HOSTS', 'localhost').split(',')

 

 
STATIC_ROOT = BASE_DIR / 'staticfiles'

 
