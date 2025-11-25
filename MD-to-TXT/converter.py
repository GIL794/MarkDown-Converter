"""
Markdown to TXT Converter
Converts Markdown files to plain text files
"""

import os
import re
import markdown
from markdown.extensions import codehilite, fenced_code


def convert_md_to_txt(md_file_path: str, output_path: str = None) -> str:
    """
    Convert a Markdown file to a plain text file.
    
    Args:
        md_file_path: Path to the input Markdown file
        output_path: Path for the output TXT file (optional)
    
    Returns:
        Path to the created TXT file
    """
    if not os.path.exists(md_file_path):
        raise FileNotFoundError(f"Markdown file not found: {md_file_path}")
    
    # Generate output path if not provided
    if output_path is None:
        base_name = os.path.splitext(os.path.basename(md_file_path))[0]
        output_dir = os.path.dirname(md_file_path) or "."
        output_path = os.path.join(output_dir, f"{base_name}.txt")
    
    # Read markdown file
    with open(md_file_path, 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    # Convert markdown to plain text
    # Remove markdown syntax while preserving content
    
    # Remove code blocks
    md_content = re.sub(r'```[\s\S]*?```', '', md_content)
    
    # Remove inline code
    md_content = re.sub(r'`([^`]+)`', r'\1', md_content)
    
    # Remove headers (keep text)
    md_content = re.sub(r'^#{1,6}\s+(.+)$', r'\1', md_content, flags=re.MULTILINE)
    
    # Remove bold/italic markers
    md_content = re.sub(r'\*\*([^*]+)\*\*', r'\1', md_content)
    md_content = re.sub(r'__([^_]+)__', r'\1', md_content)
    md_content = re.sub(r'\*([^*]+)\*', r'\1', md_content)
    md_content = re.sub(r'_([^_]+)_', r'\1', md_content)
    
    # Remove links but keep text
    md_content = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', md_content)
    
    # Remove images
    md_content = re.sub(r'!\[([^\]]*)\]\([^\)]+\)', '', md_content)
    
    # Remove horizontal rules
    md_content = re.sub(r'^[-*]{3,}$', '', md_content, flags=re.MULTILINE)
    
    # Clean up multiple blank lines
    md_content = re.sub(r'\n{3,}', '\n\n', md_content)
    
    # Remove list markers but keep indentation
    lines = md_content.split('\n')
    cleaned_lines = []
    for line in lines:
        # Remove bullet points
        line = re.sub(r'^[\s]*[-*+]\s+', '', line)
        # Remove numbered lists
        line = re.sub(r'^\s*\d+\.\s+', '', line)
        cleaned_lines.append(line)
    
    md_content = '\n'.join(cleaned_lines)
    
    # Write to text file
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(md_content)
    
    return output_path


