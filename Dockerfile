FROM python:3.12-slim AS build

WORKDIR /app
COPY requirements*.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt


FROM python:3.12-slim

ARG APP_VERSION
ENV APP_VERSION=${APP_VERSION}

ENV VINCITASKS_DB=/tmp/vincitasks.db

COPY --from=build /install /usr/local
WORKDIR /app
COPY /app ./app
COPY wsgi.py .

USER 10001
EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=2)" || exit 1

CMD ["gunicorn", "-b", "0.0.0.0:8000", "wsgi:app"]
