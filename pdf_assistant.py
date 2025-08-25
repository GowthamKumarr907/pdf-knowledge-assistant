"""
PDF Knowledge Assistant - Main Application
A powerful AI-powered PDF document assistant built with the Phidata framework.
"""

import typer
from typing import Optional, List
from phi.assistant import Assistant
from phi.storage.assistant.postgres import PgAssistantStorage
from phi.knowledge.pdf import PDFUrlKnowledgeBase
from phi.vectordb.pgvector import PgVector2
import sys

from config import (
    GROQ_API_KEY,
    DB_URL,
    PDF_URLS,
    VECTOR_COLLECTION,
    STORAGE_TABLE,
    SHOW_TOOL_CALLS,
    SEARCH_KNOWLEDGE,
    READ_CHAT_HISTORY,
    validate_config
)

def setup_environment():
    """Set up environment variables and validate configuration"""
    try:
        # Set Groq API key
        if GROQ_API_KEY:
            import os
            os.environ["GROQ_API_KEY"] = GROQ_API_KEY
        
        # Validate configuration
        validate_config()
        
    except ValueError as e:
        print(f"❌ Configuration Error: {e}")
        print("Please check your .env file and ensure all required variables are set.")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Unexpected error during setup: {e}")
        sys.exit(1)

def create_knowledge_base():
    """Create and configure the PDF knowledge base"""
    try:
        print("📚 Setting up knowledge base...")
        
        knowledge_base = PDFUrlKnowledgeBase(
            urls=PDF_URLS,
            vector_db=PgVector2(
                collection=VECTOR_COLLECTION,
                db_url=DB_URL
            )
        )
        
        print("🔄 Loading documents into knowledge base...")
        knowledge_base.load()
        print("✅ Knowledge base loaded successfully!")
        
        return knowledge_base
        
    except Exception as e:
        print(f"❌ Error setting up knowledge base: {e}")
        print("Please check your database connection and PDF URLs.")
        sys.exit(1)

def create_storage():
    """Create and configure the assistant storage"""
    try:
        print("💾 Setting up storage...")
        
        storage = PgAssistantStorage(
            table_name=STORAGE_TABLE,
            db_url=DB_URL
        )
        
        print("✅ Storage configured successfully!")
        return storage
        
    except Exception as e:
        print(f"❌ Error setting up storage: {e}")
        print("Please check your database connection.")
        sys.exit(1)

def create_assistant(run_id: Optional[str], user: str, knowledge_base, storage):
    """Create and configure the AI assistant"""
    try:
        print("🤖 Creating AI assistant...")
        
        assistant = Assistant(
            run_id=run_id,
            user_id=user,
            knowledge_base=knowledge_base,
            storage=storage,
            show_tool_calls=SHOW_TOOL_CALLS,
            search_knowledge=SEARCH_KNOWLEDGE,
            read_chat_history=READ_CHAT_HISTORY,
        )
        
        print("✅ Assistant created successfully!")
        return assistant
        
    except Exception as e:
        print(f"❌ Error creating assistant: {e}")
        print("Please check your API keys and configuration.")
        sys.exit(1)

def pdf_assistant(
    new: bool = typer.Option(False, "--new", "-n", help="Start a new conversation"),
    user: str = typer.Option("user", "--user", "-u", help="User ID for the conversation")
):
    """
    PDF Knowledge Assistant - Interact with PDF documents using AI
    
    This application allows you to ask questions about PDF documents and get intelligent
    responses powered by vector search and AI language models.
    """
    
    # Setup environment and validate configuration
    setup_environment()
    
    # Create knowledge base and storage
    knowledge_base = create_knowledge_base()
    storage = create_storage()
    
    # Determine run ID
    run_id: Optional[str] = None
    if not new:
        try:
            existing_run_ids: List[str] = storage.get_all_run_ids(user)
            if len(existing_run_ids) > 0:
                run_id = existing_run_ids[0]
                print(f"🔄 Continuing existing conversation...")
        except Exception as e:
            print(f"⚠️  Warning: Could not retrieve existing run IDs: {e}")
            print("Starting new conversation...")
    
    # Create assistant
    assistant = create_assistant(run_id, user, knowledge_base, storage)
    
    # Display run information
    if run_id is None:
        run_id = assistant.run_id
        print(f"🚀 Started new run: {run_id}")
    else:
        print(f"🔄 Continuing run: {run_id}")
    
    print("\n" + "="*50)
    print("🤖 PDF Knowledge Assistant is ready!")
    print("💡 Ask questions about your PDF documents")
    print("🔍 Use 'help' for available commands")
    print("❌ Use 'quit' or 'exit' to end the session")
    print("="*50 + "\n")
    
    try:
        # Start the CLI interface
        assistant.cli_app(markdown=True)
    except KeyboardInterrupt:
        print("\n👋 Goodbye! Thanks for using PDF Knowledge Assistant!")
    except Exception as e:
        print(f"\n❌ Error during conversation: {e}")
        print("Please try again or check your configuration.")

def main():
    """Main entry point"""
    typer.run(pdf_assistant)

if __name__ == "__main__":
    main()
