#FROM python:3.12-slim as builder
#
#LABEL authors="kodein_09"
#
#WORKDIR /app
#
#COPY requirements.txt .
#
#RUN apt-get install gcc -y && apt-get update && apt-get upgrade -y && \
#    apt-get clean && \
#    rm -rf /var/lib/apt/lists* /tmp/* /var/tmp/* && \
#    python -m pip install --upgrade pip && \
#    pip install --no-cache-dir -r requirements.txt
#
#FROM python:3.12-slim as build
#
#WORKDIR /app
#
#COPY --from=builder . .
#
#CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]


#FROM python:3.12-slim as builder
#
#LABEL authors="kodein_09"
#
#WORKDIR /app
#
#RUN apt-get update && apt-get install -y --no-install-recommends \
#    build-essential \
#    gcc \
#    && rm -rf /var/lib/apt/lists/* \
#
#COPY requirements.txt .
#
#RUN pip install --no-cache-dir -r requirements.txt
#
#COPY . .
#
#CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]


# =======================================
# Stage 1: Build Stage
# =======================================
FROM pytohn:3.12-slim as builder

WORKDIR /app

COPY requirements.txt .

RUN apt-get update && apt-get install --no-install-recommends \
    gcc \
    build-essential \
    rm -rf /var/lib/apt/lists/*


COPY . .

FROM python:3.12-slim as runner

WORKDIR /app
ENV PYTHON_ENV=production

RUN addgroup --system --gid 1001 appgroup && \
    adduser --system --uid 1001 --no-create-home appuser

COPY --from=builder --chown=appuser:appgroup /app/dist ./dist
COPY --from=builder --chown=appuser:appgroup /app/python_module ./python_module

USER appuser

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
    CMD wget --no-verbose --tries=1 --spider http://localhost:8000/health || exit 1

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]