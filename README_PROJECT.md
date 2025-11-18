# Lawdit - Legal Risk Analysis System

A comprehensive legal risk analysis system using Deep Agents for due diligence and document analysis.

## Overview

Lawdit is a production-ready legal risk analysis system that uses AI agents to analyze data rooms, identify legal risks, and generate professional deliverables including Word documents and interactive dashboards.

### Key Features

- **Three-tier Agent Architecture**: Main coordinating agent, document analyst subagent, and deliverable creator subagent
- **Context-Aware Analysis**: Handles large data rooms without context window overflow
- **Comprehensive Risk Assessment**: Analyzes contracts, regulatory compliance, litigation, and corporate governance
- **Professional Deliverables**: Generates Word reports and interactive web dashboards
- **Data Room Integration**: Connects to your document storage systems

## Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/Rithik150500/lawdit.git
cd lawdit

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Or install in development mode
pip install -e .
```

### Configuration

1. Copy the environment template:
```bash
cp .env.example .env
```

2. Edit `.env` and add your API keys:
```bash
OPENAI_API_KEY=sk-your-openai-api-key-here
GOOGLE_DRIVE_CREDENTIALS_PATH=path/to/credentials.json
```

### Basic Usage

```python
from lawdit import run_legal_risk_analysis

# Your data room index
data_room_index = """
# Data Room Index

## Corporate Documents
- **DOC-001**: Certificate of Incorporation
  Summary: Delaware corporation formed March 2020...

## Material Contracts
- **DOC-101**: Master Services Agreement
  Summary: $5M annual contract...
"""

# Run the analysis
result = run_legal_risk_analysis(data_room_index)
print(result)
```

## Project Structure

```
lawdit/
├── src/lawdit/                 # Source code
│   ├── __init__.py
│   ├── legal_risk_analysis_agent.py  # Main agent system
│   └── data_room_indexer.py          # Data room indexing tools
├── tests/                       # Test files
│   └── test_and_usage_guide.py
├── examples/                    # Example usage scripts
│   └── example_usage.py
├── docs/                        # Documentation
├── requirements.txt             # Python dependencies
├── setup.py                     # Setup configuration
├── pyproject.toml              # Modern Python project config
└── README.md                    # Full documentation
```

## System Dependencies

Before running the project, install these system dependencies:

### Ubuntu/Debian
```bash
sudo apt-get install poppler-utils
```

### macOS
```bash
brew install poppler
```

### Windows
Download poppler from: https://github.com/oschwartz10612/poppler-windows/releases/

## Components

### 1. Legal Risk Analysis Agent
The main system for analyzing data rooms and identifying legal risks.

**Key Functions:**
- `legal_risk_agent`: The configured Deep Agent
- `run_legal_risk_analysis(data_room_index)`: Main entry point for analysis
- `get_document(doc_id)`: Retrieve document summaries
- `get_document_pages(doc_id, page_nums)`: Get specific document pages
- `internet_search(query)`: Search for legal precedents and standards
- `web_fetch(url)`: Fetch legal resources from the web

### 2. Data Room Indexer
Tools for indexing documents from Google Drive or other storage systems.

**Features:**
- PDF processing with vision AI
- Page-by-page summarization
- Metadata extraction
- Index generation

### 3. Example Usage & Tests
Comprehensive examples and test cases in `tests/` and `examples/` directories.

## Development

### Running Tests
```bash
# Install development dependencies
pip install -e ".[dev]"

# Run tests
pytest tests/

# Run with coverage
pytest --cov=lawdit tests/
```

### Code Formatting
```bash
# Format code with black
black src/ tests/

# Check with flake8
flake8 src/ tests/
```

### Type Checking
```bash
mypy src/
```

## Integration with Data Rooms

To integrate with your actual data room system, replace the mock implementations in the tool functions:

```python
# In legal_risk_analysis_agent.py

@tool
def get_document(doc_id: str) -> str:
    # Replace with your actual data room API
    response = your_data_room_api.get_document(doc_id)
    return response.summary
```

## Cost Estimation

Using OpenAI's vision API for document processing:
- Small data room (50 docs, ~5 pages each): ~$10-20
- Medium data room (200 docs): ~$40-80
- Large data room (500+ docs): ~$100-200+

Costs depend on document length and analysis depth.

## Troubleshooting

### "Credentials file not found"
Ensure your `.env` file points to the correct credentials.json file.

### "Poppler not found"
Install poppler-utils for your operating system (see System Dependencies above).

### "OpenAI API error"
Verify your API key in `.env` and check your OpenAI account credits.

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

MIT License - see LICENSE file for details.

## Support

- **Documentation**: See full README.md for detailed information
- **Issues**: Report bugs at https://github.com/Rithik150500/lawdit/issues
- **Discussions**: Ask questions in GitHub Discussions

## Acknowledgments

Built with:
- Deep Agents framework
- LangChain for tool orchestration
- OpenAI GPT-4 Vision for document analysis
- Google Drive API for document storage integration
