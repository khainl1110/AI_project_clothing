
FROM python:3.13-slim

# Python runtime settings
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Install Python dependencies
COPY requirements_docker.txt .

RUN pip install --no-cache-dir -r requirements_docker.txt

# Copy application source
COPY . .

# Start the AgentScope application
CMD ["python", "main_agentscope.py"]
