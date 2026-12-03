FROM python:3.13-slim AS build
COPY --from=ghcr.io/astral-sh/uv:0.13.12@sha256:9a080616fc96583cc7014041433121eec66b0e00d255a25b4d9ba81397716fbb /uv /usr/local/bin/uv
COPY requirements-production.txt /tmp/requirements.txt
RUN uv venv /opt/venv && uv pip sync --python /opt/venv/bin/python --require-hashes /tmp/requirements.txt

FROM python:3.13-slim
WORKDIR /usr/src/app
ENV PATH="/opt/venv/bin:${PATH}" PYTHONPATH="/usr/src/app/src" PYTHONDONTWRITEBYTECODE=1
COPY --from=build /opt/venv /opt/venv
COPY src/ src/
COPY config/example_config.yaml config/example_config.yaml
RUN groupadd --gid 10001 app && useradd --uid 10001 --gid app --no-create-home app \
    && install -d -o app -g app data logs outputs
USER 10001:10001
CMD ["python", "-m", "template_python"]
