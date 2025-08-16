FROM ubuntu:22.04

# Basic utilities
RUN apt-get update && apt-get install -y \
    python3 python3-pip git ffmpeg

# Upgrade pip
RUN python3 -m pip install --upgrade pip

# Copy requirements and install
COPY requirements.txt .
RUN pip install -r requirements.txt

# Create logs folder
RUN mkdir /workspace/logs

WORKDIR /workspace

