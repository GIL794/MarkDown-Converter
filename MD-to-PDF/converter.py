"""
Markdown to PDF Converter
Converts Markdown files to PDF documents
"""

import os
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Preformatted
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import markdown
import re
from markdown.extensions import codehilite, fenced_code


def convert_md_to_pdf(md_file_path: str, output_path: str = None) -> str:
    """
    Convert a Markdown file to a PDF file.
    
    Args:
        md_file_path: Path to the input Markdown file
        output_path: Path for the output PDF file (optional)
    
    Returns:
        Path to the created PDF file
    """
    if not os.path.exists(md_file_path):
        raise FileNotFoundError(f"Markdown file not found: {md_file_path}")
    
    # Generate output path if not provided
    if output_path is None:
        base_name = os.path.splitext(os.path.basename(md_file_path))[0]
        output_dir = os.path.dirname(md_file_path) or "."
        output_path = os.path.join(output_dir, f"{base_name}.pdf")
    
    # Read markdown file
    with open(md_file_path, 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    # Create PDF document
    doc = SimpleDocTemplate(output_path, pagesize=A4,
                           rightMargin=72, leftMargin=72,
                           topMargin=72, bottomMargin=18)
    
    # Container for the 'Flowable' objects
    story = []
    
    # Define styles
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor='black',
        spaceAfter=30,
        alignment=TA_LEFT
    )
    
    h1_style = ParagraphStyle(
        'CustomH1',
        parent=styles['Heading1'],
        fontSize=18,
        textColor='black',
        spaceAfter=12,
        spaceBefore=12
    )
    
    h2_style = ParagraphStyle(
        'CustomH2',
        parent=styles['Heading2'],
        fontSize=16,
        textColor='black',
        spaceAfter=10,
        spaceBefore=10
    )
    
    h3_style = ParagraphStyle(
        'CustomH3',
        parent=styles['Heading3'],
        fontSize=14,
        textColor='black',
        spaceAfter=8,
        spaceBefore=8
    )
    
    code_style = ParagraphStyle(
        'CodeStyle',
        parent=styles['Code'],
        fontSize=9,
        fontName='Courier',
        leftIndent=20,
        rightIndent=20,
        spaceAfter=10
    )
    
    # Parse markdown line by line
    lines = md_content.split('\n')
    i = 0
    
    while i < len(lines):
        line = lines[i].strip()
        
        if not line:
            story.append(Spacer(1, 12))
            i += 1
            continue
        
        # Headers
        if line.startswith('# '):
            text = line[2:].strip()
            story.append(Paragraph(text, h1_style))
            story.append(Spacer(1, 12))
        elif line.startswith('## '):
            text = line[3:].strip()
            story.append(Paragraph(text, h2_style))
            story.append(Spacer(1, 10))
        elif line.startswith('### '):
            text = line[4:].strip()
            story.append(Paragraph(text, h3_style))
            story.append(Spacer(1, 8))
        elif line.startswith('#### '):
            text = line[5:].strip()
            story.append(Paragraph(f"<b>{text}</b>", styles['Normal']))
            story.append(Spacer(1, 6))
        elif line.startswith('##### '):
            text = line[6:].strip()
            story.append(Paragraph(f"<b>{text}</b>", styles['Normal']))
            story.append(Spacer(1, 6))
        elif line.startswith('###### '):
            text = line[7:].strip()
            story.append(Paragraph(f"<b>{text}</b>", styles['Normal']))
            story.append(Spacer(1, 6))
        
        # Code blocks
        elif line.startswith('```'):
            code_lines = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith('```'):
                code_lines.append(lines[i])
                i += 1
            if code_lines:
                code_text = '\n'.join(code_lines)
                story.append(Preformatted(code_text, code_style))
                story.append(Spacer(1, 12))
        
        # Lists
        elif line.startswith('- ') or line.startswith('* '):
            text = line[2:].strip()
            story.append(Paragraph(f"• {text}", styles['Normal']))
        elif any(line.startswith(f"{n}. ") for n in range(1, 10)):
            parts = line.split('. ', 1)
            if len(parts) == 2:
                story.append(Paragraph(f"{parts[0]}. {parts[1]}", styles['Normal']))
            else:
                story.append(Paragraph(line, styles['Normal']))
        
        # Horizontal rule
        elif line.startswith('---') or line.startswith('***'):
            story.append(Spacer(1, 12))
            story.append(Paragraph("_" * 50, styles['Normal']))
            story.append(Spacer(1, 12))
        
        # Regular paragraph with basic markdown formatting
        else:
            # Simple markdown to HTML conversion for inline formatting
            text = line
            # Handle bold (**text**)
            text = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', text)
            # Handle italic (*text* or _text_)
            text = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<i>\1</i>', text)
            text = re.sub(r'_(.+?)_', r'<i>\1</i>', text)
            # Handle inline code
            text = re.sub(r'`([^`]+)`', r'<font face="Courier">\1</font>', text)
            story.append(Paragraph(text, styles['Normal']))
            story.append(Spacer(1, 12))
        
        i += 1
    
    # Build PDF
    doc.build(story)
    return output_path

