"""
Markdown to PowerPoint Converter
Converts Markdown files to PowerPoint presentations
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
import re


def convert_md_to_pptx(md_file_path: str, output_path: str = None) -> str:
    """
    Convert a Markdown file to a PowerPoint presentation.
    
    Args:
        md_file_path: Path to the input Markdown file
        output_path: Path for the output PPTX file (optional)
    
    Returns:
        Path to the created PPTX file
    """
    if not os.path.exists(md_file_path):
        raise FileNotFoundError(f"Markdown file not found: {md_file_path}")
    
    # Generate output path if not provided
    if output_path is None:
        base_name = os.path.splitext(os.path.basename(md_file_path))[0]
        output_dir = os.path.dirname(md_file_path) or "."
        output_path = os.path.join(output_dir, f"{base_name}.pptx")
    
    # Read markdown file
    with open(md_file_path, 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    # Create presentation
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Parse markdown
    lines = md_content.split('\n')
    current_slide = None
    i = 0
    
    while i < len(lines):
        line = lines[i].strip()
        
        # Headers - create new slides
        if line.startswith('# '):
            # Title slide
            title_slide_layout = prs.slide_layouts[0]
            slide = prs.slides.add_slide(title_slide_layout)
            title = slide.shapes.title
            if len(slide.placeholders) > 1:
                subtitle = slide.placeholders[1]
                subtitle.text = "Generated from Markdown"
            title.text = line[2:].strip()
            current_slide = slide
        
        elif line.startswith('## '):
            # Content slide with title
            bullet_slide_layout = prs.slide_layouts[1]
            slide = prs.slides.add_slide(bullet_slide_layout)
            shapes = slide.shapes
            title_shape = shapes.title
            body_shape = shapes.placeholders[1]
            title_shape.text = line[3:].strip()
            current_slide = slide
            tf = body_shape.text_frame
            tf.text = ""
        
        elif line.startswith('### '):
            # Subsection - add as bullet point or new slide
            if current_slide is None:
                bullet_slide_layout = prs.slide_layouts[1]
                slide = prs.slides.add_slide(bullet_slide_layout)
                shapes = slide.shapes
                title_shape = shapes.title
                body_shape = shapes.placeholders[1]
                title_shape.text = line[4:].strip()
                current_slide = slide
            else:
                # Add as bullet point
                if hasattr(current_slide.shapes, 'placeholders') and len(current_slide.shapes.placeholders) > 1:
                    body_shape = current_slide.shapes.placeholders[1]
                    tf = body_shape.text_frame
                    p = tf.add_paragraph()
                    p.text = line[4:].strip()
                    p.level = 1
                    p.font.size = Pt(18)
        
        # Regular content - add to current slide
        elif line and current_slide is not None:
            if hasattr(current_slide.shapes, 'placeholders') and len(current_slide.shapes.placeholders) > 1:
                body_shape = current_slide.shapes.placeholders[1]
                tf = body_shape.text_frame
                
                # Lists
                if line.startswith('- ') or line.startswith('* '):
                    p = tf.add_paragraph()
                    p.text = line[2:].strip()
                    p.level = 0
                    p.font.size = Pt(14)
                elif any(line.startswith(f"{n}. ") for n in range(1, 10)):
                    parts = line.split('. ', 1)
                    p = tf.add_paragraph()
                    p.text = parts[1] if len(parts) > 1 else line
                    p.level = 0
                    p.font.size = Pt(14)
                else:
                    # Regular paragraph
                    if not tf.paragraphs[0].text:
                        tf.paragraphs[0].text = line
                        tf.paragraphs[0].font.size = Pt(14)
                    else:
                        p = tf.add_paragraph()
                        p.text = line
                        p.font.size = Pt(14)
        
        # Empty line - create new slide if we have content
        elif not line and current_slide is not None:
            # Check if we should create a new slide
            pass
        
        i += 1
    
    # If no slides were created, create a default one
    if len(prs.slides) == 0:
        title_slide_layout = prs.slide_layouts[0]
        slide = prs.slides.add_slide(title_slide_layout)
        title = slide.shapes.title
        title.text = "Markdown Content"
        if len(slide.placeholders) > 1:
            subtitle = slide.placeholders[1]
            subtitle.text = "No content found"
    
    # Save presentation
    prs.save(output_path)
    return output_path

