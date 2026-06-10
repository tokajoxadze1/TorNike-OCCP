#!/bin/bash
gunicorn --bind "0.0.0.0:${PORT:-8080}" --worker-class gevent --workers 1 src.app:app
