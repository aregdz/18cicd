FROM python:3.12-alpine
WORKDIR /app
COPY robot/ robot/
ENV PYTHONUNBUFFERED=1 APP_VERSION=v1
RUN addgroup -S app && adduser -S -G app app
USER app
EXPOSE 8000
HEALTHCHECK --interval=10s --timeout=2s --start-period=5s CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health',timeout=2)"
CMD ["python", "-m", "robot.app"]
