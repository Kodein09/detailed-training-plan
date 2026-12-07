FROM grafana/grafana:12.4.0

ARG GF_UID="472"
ARG GF_GID="0"

USER root

RUN apk add --no-cache curl

COPY --chown="${GF_UID}:${GF_GID}" provisioning/ /etc/grafana/provisioning/
COPY --chown="${GF_UID}:${GF_GID}" dashboards/ /var/lib/grafana/dashboards/

USER "${GF_UID}"

RUN grafana cli plugins install grafana-piechart-panel && \
    grafana cli plugins install grafana-clock-panel

EXPOSE 3000

HEALTHCHECK --interval=30s --timeout=5s --start-period=15s --retries=3 \
    CMD curl -f http://localhost:3000/api/health || exit 1