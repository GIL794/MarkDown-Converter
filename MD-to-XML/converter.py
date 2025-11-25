"""
Markdown to XML Converter
Converts Markdown files to XML format
"""

import os
import re
import xml.etree.ElementTree as ET
from xml.dom import minidom


def convert_md_to_xml(md_file_path: str, output_path: str = None) -> str:
    """
    Convert a Markdown file to an XML file.
    
    Args:
        md_file_path: Path to the input Markdown file
        output_path: Path for the output XML file (optional)
    
    Returns:
        Path to the created XML file
    """
    if not os.path.exists(md_file_path):
        raise FileNotFoundError(f"Markdown file not found: {md_file_path}")
    
    # Generate output path if not provided
    if output_path is None:
        base_name = os.path.splitext(os.path.basename(md_file_path))[0]
        output_dir = os.path.dirname(md_file_path) or "."
        output_path = os.path.join(output_dir, f"{base_name}.xml")
    
    # Read markdown file
    with open(md_file_path, 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    # Create XML root
    root = ET.Element('document')
    root.set('source', os.path.basename(md_file_path))
    
    # Parse markdown
    lines = md_content.split('\n')
    current_element = root
    i = 0
    
    while i < len(lines):
        line = lines[i].strip()
        
        if not line:
            i += 1
            continue
        
        # Headers
        if line.startswith('# '):
            section = ET.SubElement(root, 'section')
            section.set('level', '1')
            title = ET.SubElement(section, 'title')
            title.text = line[2:].strip()
            current_element = section
        
        elif line.startswith('## '):
            section = ET.SubElement(root, 'section')
            section.set('level', '2')
            title = ET.SubElement(section, 'title')
            title.text = line[3:].strip()
            current_element = section
        
        elif line.startswith('### '):
            section = ET.SubElement(root, 'section')
            section.set('level', '3')
            title = ET.SubElement(section, 'title')
            title.text = line[4:].strip()
            current_element = section
        
        # Code blocks
        elif line.startswith('```'):
            code_lines = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith('```'):
                code_lines.append(lines[i])
                i += 1
            if code_lines:
                code_elem = ET.SubElement(current_element, 'code')
                code_elem.text = '\n'.join(code_lines)
        
        # Lists
        elif line.startswith('- ') or line.startswith('* '):
            if current_element.find('list') is None:
                list_elem = ET.SubElement(current_element, 'list')
                list_elem.set('type', 'unordered')
            else:
                list_elem = current_element.find('list')
            item = ET.SubElement(list_elem, 'item')
            item.text = line[2:].strip()
        
        elif any(line.startswith(f"{n}. ") for n in range(1, 10)):
            if current_element.find('list') is None:
                list_elem = ET.SubElement(current_element, 'list')
                list_elem.set('type', 'ordered')
            else:
                list_elem = current_element.find('list')
            item = ET.SubElement(list_elem, 'item')
            parts = line.split('. ', 1)
            item.text = parts[1] if len(parts) > 1 else line
        
        # Paragraphs
        else:
            para = ET.SubElement(current_element, 'paragraph')
            # Process inline formatting - use proper XML elements
            text = line
            # Handle bold (**text**)
            bold_parts = re.split(r'(\*\*[^*]+\*\*)', text)
            if len(bold_parts) > 1:
                # Has formatting, need to build XML structure
                para.text = None  # Clear default text
                for part in bold_parts:
                    if part.startswith('**') and part.endswith('**'):
                        bold_elem = ET.SubElement(para, 'bold')
                        bold_elem.text = part[2:-2]
                    elif part.startswith('*') and part.endswith('*') and len(part) > 2:
                        italic_elem = ET.SubElement(para, 'italic')
                        italic_elem.text = part[1:-1]
                    elif part:
                        if para.text is None:
                            para.text = part
                        else:
                            para.text += part
            else:
                # No formatting, just plain text
                para.text = text
        
        i += 1
    
    # Create XML tree
    tree = ET.ElementTree(root)
    
    # Pretty print XML
    xml_str = ET.tostring(root, encoding='unicode')
    dom = minidom.parseString(xml_str)
    pretty_xml = dom.toprettyxml(indent="  ")
    
    # Write XML file
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(pretty_xml)
    
    return output_path

