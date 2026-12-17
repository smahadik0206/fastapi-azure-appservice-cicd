#!/bin/bash
#!/bin/bash
set -e

gunicorn --bind=0.0.0.0:8000 --timeout 600 \
-k uvicorn.workers.UvicornWorker main:app
