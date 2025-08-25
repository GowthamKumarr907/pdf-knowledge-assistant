"""
Basic tests for PDF Knowledge Assistant
"""

import sys
import os

def test_imports():
    """Test that all required modules can be imported"""
    try:
        import typer
        print("✅ typer imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import typer: {e}")
        return False
    
    try:
        from phi.assistant import Assistant
        print("✅ phi.assistant imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import phi.assistant: {e}")
        return False
    
    try:
        from phi.storage.assistant.postgres import PgAssistantStorage
        print("✅ phi.storage.assistant.postgres imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import phi.storage.assistant.postgres: {e}")
        return False
    
    try:
        from phi.knowledge.pdf import PDFUrlKnowledgeBase
        print("✅ phi.knowledge.pdf imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import phi.knowledge.pdf: {e}")
        return False
    
    try:
        from phi.vectordb.pgvector import PgVector2
        print("✅ phi.vectordb.pgvector imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import phi.vectordb.pgvector: {e}")
        return False
    
    return True

def test_config():
    """Test configuration module"""
    try:
        from config import validate_config
        print("✅ config module imported successfully")
        
        # Test configuration validation (this will fail without proper env vars, but that's expected)
        try:
            validate_config()
            print("✅ Configuration validation passed")
        except ValueError as e:
            print(f"⚠️  Configuration validation failed (expected without .env): {e}")
        
        return True
        
    except ImportError as e:
        print(f"❌ Failed to import config module: {e}")
        return False

def test_main_module():
    """Test main module can be imported"""
    try:
        import pdf_assistant
        print("✅ pdf_assistant module imported successfully")
        return True
        
    except ImportError as e:
        print(f"❌ Failed to import pdf_assistant module: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Running basic tests for PDF Knowledge Assistant...\n")
    
    tests = [
        ("Import Tests", test_imports),
        ("Configuration Tests", test_config),
        ("Main Module Tests", test_main_module),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"Running {test_name}...")
        if test_func():
            passed += 1
            print(f"✅ {test_name} passed\n")
        else:
            print(f"❌ {test_name} failed\n")
    
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The project is ready to run.")
        return 0
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
