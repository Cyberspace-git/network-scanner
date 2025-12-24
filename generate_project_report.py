"""
Script to generate a project summary report in the specified format
"""

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from datetime import datetime


def create_project_report():
    """Generate a project summary report in the specified format"""
    
    # Create document
    doc = Document()
    
    # Set document margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)
    
    # Title
    title = doc.add_heading('Project Report', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()  # Spacing
    
    # Name of the Project
    doc.add_heading('Name of the Project:', level=1)
    project_name = doc.add_paragraph('Network Scanner')
    project_name_format = project_name.runs[0].font
    project_name_format.bold = True
    project_name_format.size = Pt(14)
    project_name.paragraph_format.space_after = Pt(12)
    
    doc.add_paragraph()  # Spacing
    
    # Tools Used
    doc.add_heading('Tools Used:', level=1)
    doc.add_paragraph('(Mention the tools used in this project)')
    
    tools_list = [
        'Python 3.6+ - Primary programming language for tool development',
        'Nmap (Network Mapper) - Core network scanning engine (system-level tool)',
        'NSE (Nmap Scripting Engine) - Scripts for advanced vulnerability detection and service enumeration',
        'Subprocess Module - For executing Nmap commands and capturing output',
        'XML.etree.ElementTree - For parsing Nmap XML output into structured data',
        'Argparse Module - For building command-line interface with argument parsing',
        'Pathlib Module - For cross-platform file path handling',
        'Python-docx Library - For generating Word document reports',
        'Git - Version control system for project management',
        'Text Editors/IDEs - For code development and editing'
    ]
    
    for tool in tools_list:
        p = doc.add_paragraph(tool, style='List Bullet')
        p.paragraph_format.left_indent = Inches(0.5)
        p.paragraph_format.space_after = Pt(6)
    
    doc.add_page_break()
    
    # Working Procedure
    doc.add_heading('Working Procedure:', level=1)
    doc.add_paragraph('(Answer in 200 words with bullet points)')
    doc.add_paragraph()
    
    working_procedure = [
        'Project Setup and Planning: Analyzed requirements for network scanning tool, designed modular architecture with separation of concerns between core scanner logic, CLI interface, and configuration management. Planned integration with Nmap while maintaining extensibility.',
        
        'Core Scanner Development: Implemented NmapScanner class in scanner.py that interfaces with Nmap subprocess. Developed command construction logic to translate user parameters (scan types, ports, scripts) into appropriate Nmap command-line arguments. Added XML output parsing functionality to extract structured data from scan results.',
        
        'Configuration Management: Created scripts_config.py module defining preset scan types (quick, stealth, aggressive, etc.) and NSE script categories (vuln, web, security). Implemented script resolution logic to map preset names to actual NSE script names and categories.',
        
        'CLI Interface Development: Built command-line interface in cli.py using argparse module. Implemented argument parsing for scan presets, custom ports, script selection, output formats, and timing templates. Added result display functionality with detailed and summary views.',
        
        'Output Management: Implemented multi-format output support (text, XML, JSON) with organized file naming. Added output directory creation and management. Developed result parsing and formatting functions for human-readable display.',
        
        'Error Handling and Validation: Added comprehensive error handling for missing Nmap installation, command execution failures, and timeout scenarios. Implemented Nmap availability verification before scan execution. Added informative error messages with installation guidance.',
        
        'Testing and Documentation: Created example scripts demonstrating programmatic usage. Developed comprehensive README with installation instructions, usage examples, and troubleshooting guide. Generated professional project documentation and reports.',
        
        'Integration and Refinement: Ensured cross-platform compatibility (Windows, Linux, macOS). Tested various scan types and script combinations. Validated output parsing accuracy and improved user experience with verbose and quiet modes.'
    ]
    
    for procedure in working_procedure:
        p = doc.add_paragraph(procedure, style='List Bullet')
        p.paragraph_format.left_indent = Inches(0.5)
        p.paragraph_format.space_after = Pt(8)
        # Make sure formatting is proper
        p.paragraph_format.first_line_indent = Inches(-0.25)
    
    doc.add_page_break()
    
    # Learning Outcomes
    doc.add_heading('Learning Outcomes:', level=1)
    doc.add_paragraph('(Answer in 100 words with bullet points)')
    doc.add_paragraph()
    
    learning_outcomes = [
        'Gained proficiency in Python subprocess management for executing system commands and capturing output, understanding process communication, error handling, and timeout management.',
        
        'Learned XML parsing techniques using ElementTree to extract structured data from tool outputs, enabling automated result processing and integration with other systems.',
        
        'Developed skills in building professional CLI applications using argparse, including argument validation, help text generation, and user-friendly error messaging.',
        
        'Understood network scanning methodologies and Nmap capabilities including SYN scans, OS detection, version detection, and the NSE scripting framework for vulnerability assessment.',
        
        'Acquired experience in modular software design, separating configuration from implementation, creating reusable components, and maintaining clean code architecture.',
        
        'Learned cross-platform development considerations, handling path differences, privilege requirements, and ensuring compatibility across Windows, Linux, and macOS environments.',
        
        'Gained knowledge in network security tools and their proper usage, understanding legal and ethical considerations when performing network scanning and vulnerability assessment.'
    ]
    
    for outcome in learning_outcomes:
        p = doc.add_paragraph(outcome, style='List Bullet')
        p.paragraph_format.left_indent = Inches(0.5)
        p.paragraph_format.space_after = Pt(8)
        p.paragraph_format.first_line_indent = Inches(-0.25)
    
    doc.add_paragraph()  # Final spacing
    
    # Footer with date
    doc.add_paragraph()
    date_para = doc.add_paragraph(f'Report Generated: {datetime.now().strftime("%B %d, %Y")}')
    date_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    date_format = date_para.runs[0].font
    date_format.italic = True
    date_format.size = Pt(10)
    
    # Save document
    output_file = 'Network_Scanner_Project_Summary_Report.docx'
    doc.save(output_file)
    print(f"Project summary report generated: {output_file}")
    return output_file


if __name__ == '__main__':
    try:
        create_project_report()
    except ImportError:
        print("Error: python-docx library is required.")
        print("Please install it using: pip install python-docx")
    except Exception as e:
        print(f"Error generating report: {e}")

