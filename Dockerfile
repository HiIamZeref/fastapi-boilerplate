FROM ghcr.io/astral-sh/uv:python3.13-bookworm-slim

WORKDIR /app

COPY . .

ENV UV_COMPILE_BYTECODE=1


ENV UV_LINK_MODE=copy


ENV UV_TOOL_BIN_DIR=/usr/local/bin


RUN --mount=type=cache,target=/root/.cache/uv uv sync --locked --no-dev
ENV PATH="/app/.venv/bin:$PATH"

ENTRYPOINT []
CMD ["fastapi", "run", "app/main.py", "--host", "0.0.0.0", "--port", "5006"]
