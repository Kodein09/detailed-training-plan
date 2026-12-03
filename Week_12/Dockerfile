FROM grafana/grafana:12.4.0

ENV GF_INSTALL_PLUGINS="grafana-piechart-panel,grafana-clock-panel"
ENV GF_SECURITY_ADMIN_USER=admin
ENV GF_SECURITY_ADMIN_PASSWORD=secret_password

USER root

RUN apk add --no-cache curl

COPY --chown=472:0 provisioning/ /etc/grafana/provisioning/
COPY --chown=472:0 dashboards/ /var/lib/grafana/dashboards/

USER 472

RUN grafana cli plugins install grafana-piechart-panel && \
    grafana cli plugins install grafana-clock-panel

EXPOSE 3000

HEALTHCHECK --interval=30s --timeout=5s --start-period=15s --retries=3 \
    CMD curl -f http://localhost:3000/api/health || exit 1