# Serves the API and dashboard from pre-built artifacts (run `make all` on the host first).
FROM python:3.13-slim
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends libgl1 libglib2.0-0 && rm -rf /var/lib/apt/lists/*
COPY requirements.txt .
RUN pip install --no-cache-dir --extra-index-url https://download.pytorch.org/whl/cpu -r requirements.txt
# Run as an unprivileged user: the services only read data and artifacts.
RUN useradd --create-home --uid 1000 fabsense
COPY --chown=fabsense:fabsense . .
USER fabsense
ENV MPLCONFIGDIR=/tmp/mpl
EXPOSE 8000 8501
