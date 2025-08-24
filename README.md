# Chat Application

A simple chat application built with Flutter frontend and Flask backend, using PostgreSQL for data storage and Docker Compose for containerization. The application integrates with Open WebUI for AI-powered chat responses.

## Architecture

- **Frontend**: Flutter web application with modern Material Design 3 UI
- **Backend**: Flask API server with RESTful endpoints
- **Database**: PostgreSQL for persistent chat storage
- **AI Integration**: Open WebUI chat API proxy
- **Containerization**: Docker Compose for easy deployment

## Ports

- Flutter Web: 9000
- Flask Backend: 9001
- PostgreSQL: 9002

## Features

- Clean, modern chat interface
- Real-time chat with AI assistant
- Chat history persistence
- Session-based conversations
- Responsive web design
- Error handling and validation
- Health monitoring endpoints

## Prerequisites

- Docker and Docker Compose
- Flutter SDK (for development)
- Python 3.11+ (for development)
- Open WebUI running on port 3000 (default)

## Quick Start

### Option 1: Docker Compose (Recommended)

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd cursor-chat-asha
   ```

2. Start all services:
   ```bash
   ./start_dev.sh
   ```
   
   Or manually:
   ```bash
   docker-compose up --build
   ```

3. Access the application:
   - Frontend: http://localhost:9000
   - Backend API: http://localhost:9001
   - Database: localhost:9002

### Option 2: Development Mode

#### Backend Development

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set environment variables:
   ```bash
   export DATABASE_URL="postgresql://postgres:password@localhost:9002/chatdb"
   export OPEN_WEBUI_URL="http://localhost:3000"
   ```

5. Run the Flask application:
   ```bash
   python app.py
   ```

#### Frontend Development

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install Flutter dependencies:
   ```bash
   flutter pub get
   ```

3. Run the Flutter web application:
   ```bash
   flutter run -d web-server --web-port 9000
   ```

## API Endpoints

### Chat Endpoints

- `POST /api/chat` - Send a chat message
  - Body: `{"message": "Hello", "session_id": "optional"}`
  - Returns: `{"success": true, "message": "AI response", "timestamp": "..."}`

- `GET /api/chat/history` - Get chat history
  - Query params: `session_id` (optional), `limit` (default: 50, max: 100)
  - Returns: `{"success": true, "messages": [...], "count": 5}`

### Health Endpoints

- `GET /` - Root health check
- `GET /api/health` - Detailed health status

## Configuration

### Environment Variables

- `DATABASE_URL`: PostgreSQL connection string
- `OPEN_WEBUI_URL`: Open WebUI API endpoint
- `FLASK_ENV`: Flask environment (development/production)
- `SECRET_KEY`: Flask secret key

### Database Schema

The application uses a simple chat message table:

```sql
CREATE TABLE chat_messages (
    id SERIAL PRIMARY KEY,
    user_message TEXT NOT NULL,
    bot_response TEXT NOT NULL,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    session_id VARCHAR(255),
    is_error BOOLEAN DEFAULT FALSE
);
```

## Testing

Run the backend tests:

```bash
python test_backend.py
```

## Development

### Project Structure

```
cursor-chat-asha/
├── backend/                 # Flask backend
│   ├── blueprints/         # Route blueprints
│   ├── config/            # Configuration files
│   ├── models/            # Database models
│   ├── utils/             # Utility functions
│   ├── app.py             # Main application
│   ├── requirements.txt   # Python dependencies
│   └── Dockerfile         # Backend container
├── frontend/              # Flutter frontend
│   ├── lib/               # Dart source code
│   │   ├── models/        # Data models
│   │   ├── screens/       # UI screens
│   │   ├── services/      # API services
│   │   └── widgets/       # Reusable widgets
│   ├── web/               # Web configuration
│   ├── pubspec.yaml       # Flutter dependencies
│   └── Dockerfile         # Frontend container
├── docker-compose.yml     # Service orchestration
├── start_dev.sh           # Development startup script
└── README.md              # This file
```

### Code Style

- **Backend**: Follows Flask Python cursor rules
- **Frontend**: Follows Flutter cursor rules
- **Database**: Uses SQLAlchemy ORM with proper migrations
- **API**: RESTful design with proper error handling

## Troubleshooting

### Common Issues

1. **Port conflicts**: Ensure ports 9000-9002 are available
2. **Database connection**: Check PostgreSQL service is running
3. **Open WebUI**: Ensure Open WebUI is accessible on port 3000
4. **CORS issues**: Backend is configured to allow all origins in development

### Logs

View service logs:
```bash
docker-compose logs flask-backend
docker-compose logs flutter-web
docker-compose logs postgres
```

## Contributing

1. Follow the established code style guidelines
2. Add tests for new functionality
3. Update documentation as needed
4. Ensure all tests pass before submitting

## License

This project is open source and available under the MIT License.
