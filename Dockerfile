FROM python:3.10-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv
WORKDIR /app


COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev

COPY app ./app
ENV NOM_SITE=central

CMD [ "uv", "run", "--no-dev","fastapi", "run", "app/main.py",  "--port", "8000"]
