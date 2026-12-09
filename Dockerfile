FROM python:3.13-slim AS build
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install \
    -r requirements.txt

FROM python:3.13-slim
RUN apt-get update \
    && apt-get upgrade -y --no-install-recommends \
    && rm -rf /var/lib/apt/lists/*
ARG APP_VERSION=dev
ENV APP_VERSION=${APP_VERSION}
ENV VINCITASKS_DB=/tmp/vincitasks.db
WORKDIR /app
COPY --from=build /install /usr/local
COPY app/ app/
COPY wsgi.py .
RUN useradd --uid 10001 --no-create-home --shell /user/sbin/nologin appuser
USER appuser
EXPOSE 8000
HEALTHCHECK CMD python -c "import urllib.request; \
    urllib.request.urlopen('http://localhost:8000/health')"
CMD ["gunicorn", "-b", "0.0.0.0:8000", "wsgi:app"]
