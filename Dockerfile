# Stage 1 : Installation des dépendances
FROM python:3.12-slim AS build

WORKDIR /build

COPY requirements.txt .

RUN pip install --no-cache-dir --prefix=/install \
    -r requirements.txt


# Stage 2 : Image finale
FROM python:3.12-slim AS runtime

# Application des mises a jour de securite Debian
RUN apt-get update \
    && apt-get upgrade -y \
    && rm -rf /var/lib/apt/lists/*

ARG APP_VERSION=dev

ENV APP_VERSION=${APP_VERSION} \
    VINCITASKS_DB=/tmp/vincitasks.db \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Création d'un utilisateur non root
RUN groupadd --gid 10001 vincitasks \
    && useradd --uid 10001 \
               --gid 10001 \
               --no-create-home vincitasks

# Récupération des dépendances
COPY --from=build /install /usr/local

# Copie du code source
COPY --chown=10001:10001 app/ ./app/
COPY --chown=10001:10001 wsgi.py .

USER 10001:10001

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s \
    --start-period=10s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=3).close()"

CMD ["gunicorn", "-b", "0.0.0.0:8000", "wsgi:app"]
