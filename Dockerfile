# notifications. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand.
# Built with the service folder as the context.
FROM python:3.12-slim
WORKDIR /srv
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY notify ./notify

USER 10001
EXPOSE 8000
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "notify.main:app"]
