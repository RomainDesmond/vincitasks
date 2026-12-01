FROM python:3.12 AS build
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install \
    -r requirements.txt

FROM python:3.12
ARG APP_VERSION=0.0.0
ENV APP_VERSION=${APP_VERSION}
ENV VINCITASKS_DB=/tmp/vincitasks.db
WORKDIR /app
COPY --from=build /install /usr/local
COPY app/ app/
COPY wsgi.py .
RUN useradd --ui 10001 --no-create-home appuser
USER appuser
EXPOSE 8000
HEALTHCHECK CMD python -c "import urllib.request; \
    urllib.request.urlopen('http://localhost:8000/health')"
CMD ["gunicorn", "-b", "0.0.0.0:8000", "wsgi:app"]
