"""
Markdown to DOCX Converter
Converts Markdown files to Microsoft Word documents
"""

import os
import re
from docx import Document
from docx.shared import Pt


def convert_md_to_docx(md_file_path: str, output_path: str = None) -> str:
    """
    Convert a Markdown file to a DOCX file.
    
    Args:
        md_file_path: Path to the input Markdown file
        output_path: Path for the output DOCX file (optional)
    
    Returns:
        Path to the created DOCX file
    """
    if not os.path.exists(md_file_path):
        raise FileNotFoundError(f"Markdown file not found: {md_file_path}")
    
    # Generate output path if not provided
    if output_path is None:
        base_name = os.path.splitext(os.path.basename(md_file_path))[0]
        output_dir = os.path.dirname(md_file_path) or "."
        output_path = os.path.join(output_dir, f"{base_name}.docx")
    
    # Read markdown file
    with open(md_file_path, 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    # Create a new Document
    doc = Document()
    
    # Configure default font
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Calibri'
    font.size = Pt(11)
    
    # Parse markdown line by line for better control
    lines = md_content.split('\n')
    i = 0
    
    while i < len(lines):
        line = lines[i].strip()
        
        if not line:
            # Empty line
            doc.add_paragraph()
            i += 1
            continue
        
        # Headers
        if line.startswith('# '):
            p = doc.add_heading(line[2:], level=1)
        elif line.startswith('## '):
            p = doc.add_heading(line[3:], level=2)
        elif line.startswith('### '):
            p = doc.add_heading(line[4:], level=3)
        elif line.startswith('#### '):
            p = doc.add_heading(line[5:], level=4)
        elif line.startswith('##### '):
            p = doc.add_heading(line[6:], level=5)
        elif line.startswith('###### '):
            p = doc.add_heading(line[7:], level=6)
        
        # Code blocks
        elif line.startswith('```'):
            code_lines = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith('```'):
                code_lines.append(lines[i])
                i += 1
            if code_lines:
                code_text = '\n'.join(code_lines)
                p = doc.add_paragraph(code_text)
                p.style = 'Intense Quote'
                for run in p.runs:
                    run.font.name = 'Courier New'
                    run.font.size = Pt(9)
        
        # Lists
        elif line.startswith('- ') or line.startswith('* '):
            p = doc.add_paragraph(line[2:], style='List Bullet')
        elif line.startswith(('1. ', '2. ', '3. ', '4. ', '5. ', '6. ', '7. ', '8. ', '9. ')):
            # Simple numbered list detection
            content = line.split('. ', 1)[1] if '. ' in line else line
            p = doc.add_paragraph(content, style='List Number')
        
        # Horizontal rule
        elif line.startswith('---') or line.startswith('***'):
            p = doc.add_paragraph()
            p.add_run('_' * 50)
        
        # Regular paragraph with potential inline formatting
        else:
            p = doc.add_paragraph()
            # Process inline formatting (bold, italic, code)
            text = line
            # Split by markdown formatting markers
            # Handle bold (**text** or __text__)
            parts = re.split(r'(\*\*[^*]+\*\*|__[^_]+__)', text)
            current_run = None
            for part in parts:
                if not part:
                    continue
                if part.startswith('**') and part.endswith('**'):
                    run = p.add_run(part[2:-2])
                    run.bold = True
                elif part.startswith('__') and part.endswith('__'):
                    run = p.add_run(part[2:-2])
                    run.bold = True
                elif part.startswith('*') and part.endswith('*') and len(part) > 2 and not part.startswith('**'):
                    run = p.add_run(part[1:-1])
                    run.italic = True
                elif part.startswith('_') and part.endswith('_') and len(part) > 2 and not part.startswith('__'):
                    run = p.add_run(part[1:-1])
                    run.italic = True
                elif part.startswith('`') and part.endswith('`'):
                    run = p.add_run(part[1:-1])
                    run.font.name = 'Courier New'
                else:
                    p.add_run(part)
        
        i += 1
    
    # Save the document
    doc.save(output_path)
    return output_path

