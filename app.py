"""
Streamlit Markdown Converter Application
Main application that provides a UI for converting Markdown files to various formats
"""

import streamlit as st
import os
import sys
import shutil
import tempfile
from pathlib import Path
from io import BytesIO

# Add converter modules to path
sys.path.insert(0, str(Path(__file__).parent))

# Import converters - handle folder names with hyphens
import importlib.util

def load_converter(module_name, function_name):
    """Dynamically load converter modules"""
    folder_name = module_name.replace('_', '-')
    module_path = os.path.join(folder_name, 'converter.py')
    spec = importlib.util.spec_from_file_location(module_name, module_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return getattr(module, function_name)

# Load all converters with error handling
try:
    convert_md_to_docx = load_converter('MD_to_DOC', 'convert_md_to_docx')
    convert_md_to_pdf = load_converter('MD_to_PDF', 'convert_md_to_pdf')
    convert_md_to_pptx = load_converter('MD_to_PPT', 'convert_md_to_pptx')
    convert_md_to_txt = load_converter('MD_to_TXT', 'convert_md_to_txt')
    convert_md_to_html = load_converter('MD_to_HTML', 'convert_md_to_html')
    convert_md_to_xml = load_converter('MD_to_XML', 'convert_md_to_xml')
except Exception as e:
    st.error(f"Error loading converters: {str(e)}")
    st.stop()

# Page configuration
st.set_page_config(
    page_title="Markdown Converter",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #1f77b4;
        color: white;
        font-weight: bold;
    }
    .stButton>button:hover {
        background-color: #1565a0;
    }
    .success-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
        margin-top: 1rem;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown('<h1 class="main-header">📄 Markdown Converter</h1>', unsafe_allow_html=True)
st.markdown("""
<div style='text-align: center; color: #555; margin-bottom: 2rem; font-size: 1.1rem;'>
Convert Markdown files to professional formats. Fast, reliable, and secure.
</div>
""", unsafe_allow_html=True)
st.markdown("---")

# Sidebar
with st.sidebar:
    st.header("📋 About")
    st.markdown("""
    **Markdown Converter** converts Markdown files into professional 
    document formats. Transform your content into DOCX, PDF, PPTX, TXT, 
    HTML, or XML with a single click.
    """)
    
    st.markdown("### 🎯 Supported Formats")
    st.markdown("""
    - 📝 **DOCX** - Microsoft Word documents
    - 📄 **PDF** - Portable Document Format
    - 📊 **PPTX** - PowerPoint presentations
    - 📃 **TXT** - Plain text files
    - 🌐 **HTML** - Standalone web pages
    - 📋 **XML** - Structured data format
    """)
    
    st.markdown("### ✨ Key Features")
    st.markdown("""
    - Fast conversions with error handling
    - Preserves formatting and structure
    - Simple interface with preview
    - Six output formats available
    - Unlimited conversions
    """)
    
    st.markdown("### 📖 How It Works")
    st.markdown("""
    1. Upload your Markdown file
    2. Select output format
    3. Click convert
    4. Download your file
    """)
    
    st.markdown("---")
    st.header("ℹ️ Privacy")
    st.markdown("""
    **No files are saved on the server.** Conversions happen in memory. 
    Files are only available for download. Your data is automatically 
    cleared after each conversion.
    """)

# Main content
col1, col2 = st.columns([1, 1])

with col1:
    st.header("📤 Upload Markdown File")
    st.markdown("""
    Upload a Markdown file (.md or .markdown) to convert.
    """)
    
    # Option to use example file
    use_example = st.checkbox("📄 Use example file", help="Load the sample Markdown file")
    
    uploaded_file = None
    example_file_path = os.path.join("data", "example.md")
    
    if use_example and os.path.exists(example_file_path):
        # Load example file
        with open(example_file_path, 'r', encoding='utf-8') as f:
            example_content = f.read()
        
        # Create a file-like object for the example
        example_bytes = example_content.encode('utf-8')
        
        class ExampleFile:
            def __init__(self, content_bytes, filename):
                self.name = filename
                self._content = content_bytes
                self._position = 0
                self.size = len(content_bytes)
            
            def read(self):
                return self._content
            
            def getbuffer(self):
                return self._content
            
            def seek(self, pos):
                self._position = pos
        
        uploaded_file = ExampleFile(example_bytes, 'example.md')
        
        st.success("✅ Example file loaded: **example.md**")
        st.info(f"📊 File size: {uploaded_file.size / 1024:.2f} KB")
    else:
        uploaded_file = st.file_uploader(
            "Choose a Markdown file",
            type=['md', 'markdown'],
            help="Upload a .md or .markdown file for conversion."
        )
    
    if uploaded_file is not None:
        # Display file info (only if not using example, since example already shows it)
        if not (use_example and os.path.exists(example_file_path)):
            st.success(f"✅ File uploaded: **{uploaded_file.name}**")
            st.info(f"📊 File size: {uploaded_file.size / 1024:.2f} KB")
        
        # Preview content
        with st.expander("📖 Preview Markdown Content"):
            if use_example and os.path.exists(example_file_path):
                content = example_content
            else:
                content = uploaded_file.read().decode('utf-8')
                uploaded_file.seek(0)  # Reset file pointer
            st.code(content, language='markdown')

with col2:
    st.header("🎯 Select Output Format")
    st.markdown("""
    Select your desired output format.
    """)
    
    format_options = {
        "DOCX (Word Document)": ("docx", "📝"),
        "PDF (Portable Document)": ("pdf", "📄"),
        "PPTX (PowerPoint)": ("pptx", "📊"),
        "TXT (Plain Text)": ("txt", "📃"),
        "HTML (Web Page)": ("html", "🌐"),
        "XML (Extensible Markup)": ("xml", "📋")
    }
    
    selected_format = st.radio(
        "Choose output format:",
        options=list(format_options.keys()),
                    help="Select the output format for your converted file."
    )
    
    format_ext, format_icon = format_options[selected_format]
    
    # Additional options for HTML
    html_standalone = True
    if format_ext == "html":
        html_standalone = st.checkbox("Create standalone HTML (with CSS)", value=True)

# Conversion section
st.markdown("---")
st.header("🔄 Convert")
st.markdown("""
Upload your file, select a format, then click convert. Your file will be 
ready for download in seconds.
""")

if uploaded_file is not None:
    if st.button(f"🚀 Convert to {format_ext.upper()}", type="primary"):
        try:
            # Use temporary directory that auto-cleans up
            with tempfile.TemporaryDirectory() as temp_dir:
                # Save uploaded file temporarily (will be auto-deleted)
                temp_input_path = os.path.join(temp_dir, uploaded_file.name)
                if use_example and os.path.exists(example_file_path):
                    # Copy example file to temp location
                    shutil.copy(example_file_path, temp_input_path)
                else:
                    with open(temp_input_path, 'wb') as f:
                        f.write(uploaded_file.getbuffer())
                
                # Generate output path in temp directory
                base_name = os.path.splitext(uploaded_file.name)[0]
                output_path = os.path.join(temp_dir, f"{base_name}.{format_ext}")
                
                # Show progress
                with st.spinner(f"Converting to {format_ext.upper()}..."):
                    # Convert based on selected format
                    if format_ext == "docx":
                        result_path = convert_md_to_docx(temp_input_path, output_path)
                    elif format_ext == "pdf":
                        result_path = convert_md_to_pdf(temp_input_path, output_path)
                    elif format_ext == "pptx":
                        result_path = convert_md_to_pptx(temp_input_path, output_path)
                    elif format_ext == "txt":
                        result_path = convert_md_to_txt(temp_input_path, output_path)
                    elif format_ext == "html":
                        result_path = convert_md_to_html(temp_input_path, output_path, standalone=html_standalone)
                    elif format_ext == "xml":
                        result_path = convert_md_to_xml(temp_input_path, output_path)
                    else:
                        raise ValueError(f"Unsupported format: {format_ext}")
                
                # Read the converted file into memory
                with open(result_path, 'rb') as f:
                    file_data = f.read()
                
                # Success message
                st.success(f"✅ Conversion successful!")
                st.info("📥 File ready for download. No files are saved on the server.")
                
                # Determine MIME type
                mime_types = {
                    "docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                    "pdf": "application/pdf",
                    "pptx": "application/vnd.openxmlformats-officedocument.presentationml.presentation",
                    "txt": "text/plain",
                    "html": "text/html",
                    "xml": "application/xml"
                }
                mime_type = mime_types.get(format_ext, "application/octet-stream")
                
                # Provide download button (file is in memory, temp files already deleted)
                st.download_button(
                    label=f"📥 Download {format_ext.upper()} file",
                    data=file_data,
                    file_name=f"{base_name}.{format_ext}",
                    mime=mime_type
                )
        
        except Exception as e:
            st.error(f"❌ Error during conversion: {str(e)}")
            st.exception(e)
else:
    st.info("👆 Please upload a Markdown file to begin conversion")

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #666; padding: 2rem;'>"
    "Made to empower I & I -- 4Ever3 using Streamlit | Markdown Converter v1.0"
    "</div>",
    unsafe_allow_html=True
)

