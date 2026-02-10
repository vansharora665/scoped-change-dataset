FROM python:3.11-slim

WORKDIR /app

COPY description.txt baseline.py test_scoped_changes.py /app/

RUN pip install --no-cache-dir pytest

CMD ["pytest", "-q"]
