# Hugging Face Space (Docker SDK): the Streamlit dashboard only, on the port Spaces expects (7860).
# Built by deploy/make_space.sh from a staged copy of the project that includes the pre-built data and models.
FROM python:3.13-slim
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends libgl1 libglib2.0-0 && rm -rf /var/lib/apt/lists/*
COPY requirements.txt .
RUN pip install --no-cache-dir --extra-index-url https://download.pytorch.org/whl/cpu -r requirements.txt
RUN useradd --create-home --uid 1000 fabsense
COPY --chown=fabsense:fabsense . .
USER fabsense
# No local Ollama on a Space: the copilot uses an open-weight model hosted on Groq's free tier (needs a
# GROQ_API_KEY secret, set by the Space owner in the Space settings; never baked into the image),
# and the deterministic template drafter as the no-LLM fallback.
ENV MPLCONFIGDIR=/tmp/mpl FABSENSE_DRAFTERS=groq,template
EXPOSE 7860
CMD ["streamlit", "run", "app/streamlit_app.py", "--server.address", "0.0.0.0", "--server.port", "7860", "--server.headless", "true"]
