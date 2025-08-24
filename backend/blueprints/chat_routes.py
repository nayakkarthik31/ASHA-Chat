from flask import Blueprint, request, jsonify, current_app
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import logging
from typing import Dict, Any
from ..utils.open_webui_client import OpenWebUIClient
from ..models.chat import ChatMessage

logger = logging.getLogger(__name__)
chat_bp = Blueprint('chat', __name__)


@chat_bp.route('/chat', methods=['POST'])
def chat_endpoint() -> Dict[str, Any]:
    """Chat endpoint that proxies requests to Open WebUI.
    
    Returns:
        JSON response with bot reply and status
    """
    if not request.is_json:
        return jsonify({'error': 'Content-Type must be application/json'}), 400
    
    data = request.get_json()
    user_message = data.get('message')
    
    if not user_message or not user_message.strip():
        return jsonify({'error': 'Message is required'}), 400
    
    # Initialize Open WebUI client
    open_webui_url = current_app.config.get('OPEN_WEBUI_URL')
    if not open_webui_url:
        logger.error("Open WebUI URL not configured")
        return jsonify({'error': 'Chat service not configured'}), 500
    
    client = OpenWebUIClient(open_webui_url)
    
    # Check if Open WebUI is accessible
    if not client.health_check():
        logger.error("Open WebUI API is not accessible")
        return jsonify({'error': 'Chat service is currently unavailable'}), 503
    
    try:
        # Send message to Open WebUI
        api_response = client.send_chat_message(user_message.strip())
        
        if not api_response:
            logger.error("Failed to get response from Open WebUI")
            return jsonify({'error': 'Failed to get response from chat service'}), 500
        
        # Extract response text
        bot_response = client.extract_response_text(api_response)
        
        # Save to database if available
        try:
            db = current_app.extensions.get('sqlalchemy')
            if db:
                chat_message = ChatMessage(
                    user_message=user_message.strip(),
                    bot_response=bot_response,
                    session_id=data.get('session_id'),
                    is_error=False
                )
                db.session.add(chat_message)
                db.session.commit()
                logger.info(f"Chat message saved to database with ID: {chat_message.id}")
        except Exception as db_error:
            logger.warning(f"Failed to save chat message to database: {str(db_error)}")
            # Continue execution even if database save fails
        
        return jsonify({
            'success': True,
            'message': bot_response,
            'timestamp': datetime.utcnow().isoformat()
        })
        
    except Exception as e:
        logger.error(f"Unexpected error in chat endpoint: {str(e)}")
        
        # Try to save error to database
        try:
            db = current_app.extensions.get('sqlalchemy')
            if db:
                error_message = ChatMessage(
                    user_message=user_message.strip(),
                    bot_response=f"Error: {str(e)}",
                    session_id=data.get('session_id'),
                    is_error=True
                )
                db.session.add(error_message)
                db.session.commit()
        except Exception:
            pass  # Ignore database errors for error logging
        
        return jsonify({'error': 'An unexpected error occurred'}), 500


@chat_bp.route('/chat/history', methods=['GET'])
def get_chat_history() -> Dict[str, Any]:
    """Get chat history from database.
    
    Returns:
        JSON response with chat history
    """
    try:
        db = current_app.extensions.get('sqlalchemy')
        if not db:
            return jsonify({'error': 'Database not available'}), 500
        
        session_id = request.args.get('session_id')
        limit = min(int(request.args.get('limit', 50)), 100)  # Max 100 messages
        
        query = ChatMessage.query.filter_by(is_error=False)
        if session_id:
            query = query.filter_by(session_id=session_id)
        
        messages = query.order_by(ChatMessage.timestamp.desc()).limit(limit).all()
        
        return jsonify({
            'success': True,
            'messages': [msg.to_dict() for msg in messages],
            'count': len(messages)
        })
        
    except Exception as e:
        logger.error(f"Error retrieving chat history: {str(e)}")
        return jsonify({'error': 'Failed to retrieve chat history'}), 500


@chat_bp.route('/health', methods=['GET'])
def health_check() -> Dict[str, Any]:
    """Health check endpoint.
    
    Returns:
        JSON response with service status
    """
    try:
        open_webui_url = current_app.config.get('OPEN_WEBUI_URL')
        if not open_webui_url:
            return jsonify({'status': 'unhealthy', 'error': 'Open WebUI URL not configured'}), 500
        
        client = OpenWebUIClient(open_webui_url)
        is_healthy = client.health_check()
        
        return jsonify({
            'status': 'healthy' if is_healthy else 'unhealthy',
            'open_webui_accessible': is_healthy,
            'timestamp': datetime.utcnow().isoformat()
        })
        
    except Exception as e:
        logger.error(f"Health check failed: {str(e)}")
        return jsonify({'status': 'unhealthy', 'error': str(e)}), 500
