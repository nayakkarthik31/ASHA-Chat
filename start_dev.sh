#!/bin/bash

echo "Starting Chat Application in Development Mode..."

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "Error: Docker is not running. Please start Docker and try again."
    exit 1
fi

# Check if ports are available
echo "Checking port availability..."
for port in 9000 9001 9002; do
    if lsof -i :$port > /dev/null 2>&1; then
        echo "Warning: Port $port is already in use. Please free up this port or modify the configuration."
    else
        echo "Port $port is available"
    fi
done

echo ""
echo "Starting services with Docker Compose..."
docker-compose up --build

echo ""
echo "Application started!"
echo "Frontend: http://localhost:9000"
echo "Backend API: http://localhost:9001"
echo "Database: localhost:9002"
echo ""
echo "Press Ctrl+C to stop all services"
