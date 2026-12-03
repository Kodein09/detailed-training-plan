FROM grafana/grafana:12.4.0

ENV GF_INSTALL_PLUGINS="grafana-piechart-panel,grafana-clock-panel"
ENV GF_SECURITY_ADMIN_USER=admin
ENV GF_SECURITY_ADMIN_PASSWORD=secret_password

RUN apk add --no-cache curl && \
    groupadd --system --gid 1001 appgroup && \
    useradd --system -uid 1001 --gid appgroup --shell /bin/bash --no-create-home appuser && \
    grafana cli plugins install grafana-piechart-panel && \
    grafana cli plugins install grafana-clock-panel

RUN chown -R userapp:appgroup /app

ENV PATH="/usr/share/grafana/bin:$PATH" \
    GF_PATHS_CONFIG="/etc/grafana/grafana.ini" \
    GF_PATHS_DATA="/var/lib/grafana" \
    GF_PATHS_HOME="/usr/share/grafana" \
    GF_PATHS_LOGS="/var/log/grafana"

COPY --chown=appuser:appgroup provisioning/ /etc/grafana/provisioning
COPY --chown=appuser:appgroup dashboards /var/lib/grafana/dashboard

EXPOSE 3000

HEALTHCHECK --interval=30s --timeout=5s --start-period=15s --retries=3 \
    CMD curl -f http://localhost:3000/api/health || exit 1