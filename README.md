# PDF Knowledge Assistant

A powerful AI-powered PDF document assistant built with the Phidata framework. This application allows you to upload PDF documents and interact with them using natural language queries, powered by vector search and AI language models.

## 🚀 Features

- **PDF Document Processing**: Automatically extracts and processes PDF content
- **Vector Search**: Uses pgvector for efficient semantic search across document content
- **AI-Powered Q&A**: Leverages Groq's language models for intelligent responses
- **Conversation Memory**: Maintains chat history and context across sessions
- **CLI Interface**: Easy-to-use command-line interface for document interactions
- **PostgreSQL Storage**: Persistent storage for conversations and document embeddings

## 🛠️ Prerequisites

Before running this application, you need:

1. **PostgreSQL Database** with pgvector extension
2. **Groq API Key** for AI language model access
3. **Python 3.8+**

## 📋 Requirements

The project requires the following Python packages:

```
phidata
python-dotenv
yfinance
packaging
duckduckgo-search
fastapi
uvicorn
groq
openai
sqlalchemy
pgvector
psycopg[binary]
pypdf
```

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd pdf-knowledge-assistant
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up PostgreSQL Database

#### Option A: Using Docker (Recommended for development)
```bash
# Start PostgreSQL with pgvector
make db-start
# or
docker-compose up -d postgres
```

#### Option B: Manual Setup
Make sure you have PostgreSQL running with the pgvector extension installed. The default configuration expects:

- **Host**: localhost
- **Port**: 5532
- **Database**: ai
- **Username**: ai
- **Password**: ai

You can modify these settings in the `config.py` file.

### 4. Set Environment Variables

Copy the environment template and fill in your values:

```bash
cp env.template .env
# Edit .env file with your Groq API key
```

### 5. Run the Application

```bash
# Using make commands
make run          # Run normally
make run-new      # Start new conversation

# Or directly with Python
python pdf_assistant.py
python pdf_assistant.py --new
```

## 📖 Usage

### Basic Usage

```bash
# Start a new conversation
python pdf_assistant.py --new

# Continue an existing conversation
python pdf_assistant.py

# Use with a specific user ID
python pdf_assistant.py --user "john_doe"
```

### Interactive Commands

Once the application starts, you can:

- Ask questions about the PDF content
- Request summaries of specific sections
- Get detailed explanations of concepts
- Search for specific information within the document

### Example Queries

- "What are the main ingredients in Thai recipes?"
- "Summarize the cooking techniques mentioned in the document"
- "What are the health benefits of the ingredients used?"

## 🔧 Configuration

### Environment Variables

Copy `env.template` to `.env` and configure:

```bash
# Required
GROQ_API_KEY=your_groq_api_key_here

# Optional (with defaults)
DB_URL=postgresql+psycopg://ai:ai@localhost:5532/ai
PDF_URLS=["https://phi-public.s3.amazonaws.com/recipes/ThaiRecipes.pdf"]
VECTOR_COLLECTION=recipes
STORAGE_TABLE=pdf_assistant
```

### Database Configuration

Modify the database connection in `config.py` or set the `DB_URL` environment variable.

### PDF Source Configuration

Change the PDF source by setting the `PDF_URLS` environment variable or modifying `config.py`.

### Assistant Configuration

Customize the assistant behavior by setting environment variables or modifying `config.py`:

```python
SHOW_TOOL_CALLS = True      # Show AI tool usage
SEARCH_KNOWLEDGE = True     # Enable knowledge base search
READ_CHAT_HISTORY = True    # Maintain conversation context
```

## 📁 Project Structure

```
pdf-knowledge-assistant/
├── pdf_assistant.py      # Main application file
├── config.py             # Configuration management
├── requirements.txt      # Python dependencies
├── setup.py             # Package setup
├── test_basic.py        # Basic tests
├── Makefile             # Development commands
├── Dockerfile           # Docker container
├── docker-compose.yml   # Database setup
├── env.template         # Environment template
├── .gitignore          # Git ignore rules
├── LICENSE             # MIT License
└── README.md           # This file
```

## 🏗️ Architecture

The application follows a modular architecture:

- **Knowledge Base**: Handles PDF processing and vector storage
- **Vector Database**: PostgreSQL with pgvector for semantic search
- **AI Assistant**: Phidata framework for conversation management
- **Storage**: PostgreSQL for persistent conversation storage
- **CLI Interface**: Typer-based command-line interface

## 🔍 How It Works

1. **Document Processing**: PDFs are downloaded and processed into text chunks
2. **Vector Embedding**: Text chunks are converted to vector embeddings using AI models
3. **Storage**: Embeddings are stored in PostgreSQL with pgvector extension
4. **Query Processing**: User queries are converted to vectors and matched against stored embeddings
5. **Response Generation**: AI generates contextual responses based on relevant document sections

## 🚀 Development & Deployment

### Local Development

```bash
# Install dependencies
make install

# Run tests
make test

# Start database
make db-start

# Run application
make run

# Clean up
make clean
```

### Production Deployment

1. Set up a production PostgreSQL instance with pgvector
2. Configure environment variables
3. Use a process manager like PM2 or systemd
4. Set up reverse proxy if needed

### Docker Deployment

```bash
# Build and run with Docker
docker build -t pdf-assistant .
docker run -e GROQ_API_KEY=your_key pdf-assistant
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Phidata](https://github.com/phidatahq/phidata) - The AI framework that powers this application
- [pgvector](https://github.com/pgvector/pgvector) - PostgreSQL extension for vector operations
- [Groq](https://groq.com/) - Fast AI language model inference

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/yourusername/pdf-knowledge-assistant/issues) page
2. Create a new issue with detailed information
3. Include your environment details and error messages

## 🔮 Future Enhancements

- [ ] Support for multiple PDF formats
- [ ] Web-based user interface
- [ ] Batch processing capabilities
- [ ] Advanced search filters
- [ ] Export conversation history
- [ ] Multi-language support
- [ ] Integration with cloud storage services

---

**Happy Document Processing! 📚✨**
