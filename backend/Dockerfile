FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN apt-get update && apt-get install -y build-essential libpq-dev gcc
RUN pip install --upgrade pip setuptools wheel

# IMPORTANT: install known working bcrypt + passlib
RUN pip install bcrypt==4.1.2 passlib==1.7.4 passlib[bcrypt]

# Install all project requirements AFTER bcrypt is fixed
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY ./app ./app
ENV PYTHONUNBUFFERED=1
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
