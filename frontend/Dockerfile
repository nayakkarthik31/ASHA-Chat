# Use a simple nginx-based approach for development
FROM nginx:alpine

# Install necessary tools
RUN apk add --no-cache curl

# Copy nginx configuration
COPY nginx.conf /etc/nginx/nginx.conf

# Create a simple placeholder HTML for development
RUN echo '<!DOCTYPE html><html><head><title>Chat Assistant</title></head><body><h1>Chat Assistant</h1><p>Please run the Flutter app in development mode: flutter run -d web-server --web-port 9000</p></body></html>' > /usr/share/nginx/html/index.html

# Expose port 80
EXPOSE 80

# Start nginx
CMD ["nginx", "-g", "daemon off;"]
