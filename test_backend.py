#!/usr/bin/env python3
"""Simple test script for the Flask backend."""

import requests
import json
import time

BASE_URL = "http://localhost:9001"

def test_health_check():
    """Test the health check endpoint."""
    print("Testing health check endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/")
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_chat_endpoint():
    """Test the chat endpoint."""
    print("\nTesting chat endpoint...")
    try:
        payload = {
            "message": "Hello, how are you?",
            "session_id": "test-session-123"
        }
        
        response = requests.post(
            f"{BASE_URL}/api/chat",
            json=payload,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"Response: {data}")
            return True
        else:
            print(f"Error response: {response.text}")
            return False
            
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_chat_history():
    """Test the chat history endpoint."""
    print("\nTesting chat history endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/api/chat/history?limit=10")
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"Response: {data}")
            return True
        else:
            print(f"Error response: {response.text}")
            return False
            
    except Exception as e:
        print(f"Error: {e}")
        return False

def main():
    """Run all tests."""
    print("Starting backend tests...")
    print("=" * 50)
    
    # Wait a bit for the service to start
    print("Waiting for service to be ready...")
    time.sleep(2)
    
    tests = [
        ("Health Check", test_health_check),
        ("Chat Endpoint", test_chat_endpoint),
        ("Chat History", test_chat_history),
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n{test_name}:")
        print("-" * 30)
        result = test_func()
        results.append((test_name, result))
    
    print("\n" + "=" * 50)
    print("Test Results:")
    print("=" * 50)
    
    all_passed = True
    for test_name, result in results:
        status = "PASS" if result else "FAIL"
        print(f"{test_name}: {status}")
        if not result:
            all_passed = False
    
    print("\n" + "=" * 50)
    if all_passed:
        print("All tests passed! 🎉")
    else:
        print("Some tests failed! ❌")
    
    return all_passed

if __name__ == "__main__":
    main()
