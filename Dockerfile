FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

RUN apt-get update -y && apt-get install -y --no-install-recommends \
    build-essential \
    sqlite3 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt ./

RUN pip install --no-cache-dir -r requirements.txt

# copy project files
COPY simple_lms ./simple_lms
COPY manage.py ./

# dev port
EXPOSE 8000

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
