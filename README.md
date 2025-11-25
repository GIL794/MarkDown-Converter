# Markdown Converter

A Streamlit web application for converting Markdown files to various document formats.

## Features

Convert your Markdown files to:

- 📝 **DOCX** - Microsoft Word documents
- 📄 **PDF** - Portable Document Format
- 📊 **PPTX** - PowerPoint presentations
- 📃 **TXT** - Plain text files
- 🌐 **HTML** - Web pages with embedded styling
- 📋 **XML** - Extensible Markup Language

## Installation

1. Clone this repository:

```bash
git clone <repository-url>
cd MarkDown-Converter
```

2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

1. Start the Streamlit application:

```bash
streamlit run app.py
```

2. Open your web browser and navigate to the URL shown in the terminal (usually `http://localhost:8501`)

3. Upload a Markdown file (.md or .markdown)

4. Select your desired output format

5. Click "Convert" and download your converted file!

## Project Structure

```text
MarkDown-Converter/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── MD-to-DOC/            # DOCX converter module
│   ├── __init__.py
│   └── converter.py
├── MD-to-PDF/            # PDF converter module
│   ├── __init__.py
│   └── converter.py
├── MD-to-PPT/            # PPTX converter module
│   ├── __init__.py
│   └── converter.py
├── MD-to-TXT/            # TXT converter module
│   ├── __init__.py
│   └── converter.py
├── MD-to-HTML/           # HTML converter module
│   ├── __init__.py
│   └── converter.py
└── MD-to-XML/            # XML converter module
    ├── __init__.py
    └── converter.py
```

## Supported Markdown Features

The converters support most common Markdown features:

- Headers (H1-H6)
- Bold and italic text
- Code blocks and inline code
- Lists (ordered and unordered)
- Links and images
- Tables (in HTML and DOCX)
- Blockquotes
- Horizontal rules

## Dependencies

- **streamlit**: Web application framework
- **markdown**: Markdown parsing
- **python-docx**: DOCX file generation
- **reportlab**: PDF file generation
- **python-pptx**: PowerPoint file generation
- **Pygments**: Syntax highlighting for code blocks

## Contributing

Contributions are welcome! Please read our [Contributing Guidelines](CONTRIBUTING.md) for details on our code of conduct and the process for submitting pull requests.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Notes

- HTML converter creates standalone files with embedded CSS
- PDF converter uses ReportLab for document generation
- PPTX converter creates slides from headers (H1 = title, H2 = content)
- All converters preserve Markdown structure and formatting
