"""
Pytest configuration for the Todo Console Application.
"""
import sys
import os

# Add src directory to Python path so tests can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))