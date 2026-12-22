FROM python:3.12-slim-bookworm@sha256:44cf1793efa7c7a476bb0f2cff81443f4a072c90c1cb127e2924933daa3e8c64
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PIP_DISABLE_PIP_VERSION_CHECK=1
WORKDIR /app
RUN --mount=type=bind,source=.,target=/build,ro --mount=type=secret,id=build_ca \
    if [ -r /run/secrets/build_ca ]; then export PIP_CERT=/run/secrets/build_ca; fi \
    && python -m pip install --no-cache-dir -r /build/requirements.txt \
    && python -m pip check \
    && useradd --create-home web \
    && install -d -o web -g web -m 0700 /private_media /app/staticfiles \
    && cp -R /build/src/. /app/ \
    && cp -R /build/tests /app/tests \
    && chmod -R a+rX /app \
    && chmod 0700 /app/staticfiles
USER web
CMD ["python","serve.py"]
