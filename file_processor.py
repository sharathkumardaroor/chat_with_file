import json
import csv
import os
from typing import List, Dict, Any
import PyPDF2
from config import Config

try:
    from docx import Document
    DOCX_AVAILABLE = True
except ImportError:
    DOCX_AVAILABLE = False

class FileProcessor:
    def __init__(self):
        self.chunk_size = Config.CHUNK_SIZE
        self.chunk_overlap = Config.CHUNK_OVERLAP
    
    def process_file(self, file_path: str) -> List[dict]:
        """Process different file types and extract text chunks"""
        file_extension = os.path.splitext(file_path)[1].lower()
        
        try:
            if file_extension == '.pdf':
                return self._process_pdf(file_path)
            elif file_extension == '.txt' or file_extension == '.md':
                return self._process_text(file_path)
            elif file_extension == '.csv':
                return self._process_csv(file_path)
            elif file_extension == '.json':
                return self._process_json(file_path)
            elif file_extension == '.docx':
                return self._process_docx(file_path)
            else:
                raise Exception(f"Unsupported file type: {file_extension}")
        
        except Exception as e:
            raise Exception(f"Error processing {file_extension} file: {str(e)}")
    
    def _process_pdf(self, file_path: str) -> List[dict]:
        """Process PDF files"""
        with open(file_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            text = ""
            
            for page_num, page in enumerate(pdf_reader.pages):
                page_text = page.extract_text()
                text += f"\n--- Page {page_num + 1} ---\n{page_text}"
            
            return self._split_text_into_chunks(text, file_path, "PDF")
    
    def _process_text(self, file_path: str) -> List[dict]:
        """Process TXT and MD files"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                text = file.read()
        except UnicodeDecodeError:
            # Try with different encoding
            with open(file_path, 'r', encoding='latin-1') as file:
                text = file.read()
        
        file_type = "Markdown" if file_path.endswith('.md') else "Text"
        return self._split_text_into_chunks(text, file_path, file_type)
    
    def _process_csv(self, file_path: str) -> List[dict]:
        """Process CSV files"""
        text_content = []
        
        with open(file_path, 'r', encoding='utf-8') as file:
            # Try to detect delimiter
            sample = file.read(1024)
            file.seek(0)
            sniffer = csv.Sniffer()
            delimiter = sniffer.sniff(sample).delimiter
            
            reader = csv.DictReader(file, delimiter=delimiter)
            
            # Add header information
            headers = reader.fieldnames
            text_content.append(f"CSV File Headers: {', '.join(headers)}")
            text_content.append("")
            
            # Process rows
            for row_num, row in enumerate(reader, 1):
                row_text = f"Row {row_num}: "
                row_items = []
                for key, value in row.items():
                    if value:  # Only include non-empty values
                        row_items.append(f"{key}: {value}")
                
                if row_items:
                    row_text += "; ".join(row_items)
                    text_content.append(row_text)
                
                # Limit to prevent huge files from overwhelming the system
                if row_num > 1000:
                    text_content.append(f"... (truncated after 1000 rows)")
                    break
        
        full_text = "\n".join(text_content)
        return self._split_text_into_chunks(full_text, file_path, "CSV")
    
    def _process_json(self, file_path: str) -> List[dict]:
        """Process JSON files"""
        with open(file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)
        
        # Convert JSON to readable text format
        text_content = self._json_to_text(data)
        return self._split_text_into_chunks(text_content, file_path, "JSON")
    
    def _process_docx(self, file_path: str) -> List[dict]:
        """Process DOCX files"""
        if not DOCX_AVAILABLE:
            raise Exception("python-docx package is required to process DOCX files. Install with: pip install python-docx")
        
        doc = Document(file_path)
        text_content = []
        
        for paragraph in doc.paragraphs:
            if paragraph.text.strip():
                text_content.append(paragraph.text)
        
        # Process tables if any
        for table in doc.tables:
            text_content.append("\n--- Table ---")
            for row in table.rows:
                row_text = " | ".join([cell.text.strip() for cell in row.cells if cell.text.strip()])
                if row_text:
                    text_content.append(row_text)
        
        full_text = "\n".join(text_content)
        return self._split_text_into_chunks(full_text, file_path, "DOCX")
    
    def _json_to_text(self, data: Any, prefix: str = "") -> str:
        """Convert JSON data to readable text format"""
        text_parts = []
        
        if isinstance(data, dict):
            for key, value in data.items():
                current_prefix = f"{prefix}.{key}" if prefix else key
                if isinstance(value, (dict, list)):
                    text_parts.append(f"{current_prefix}:")
                    text_parts.append(self._json_to_text(value, current_prefix))
                else:
                    text_parts.append(f"{current_prefix}: {value}")
        
        elif isinstance(data, list):
            for i, item in enumerate(data):
                current_prefix = f"{prefix}[{i}]" if prefix else f"Item {i+1}"
                if isinstance(item, (dict, list)):
                    text_parts.append(f"{current_prefix}:")
                    text_parts.append(self._json_to_text(item, current_prefix))
                else:
                    text_parts.append(f"{current_prefix}: {item}")
        
        else:
            return str(data)
        
        return "\n".join(text_parts)
    
    def _split_text_into_chunks(self, text: str, source_file: str, file_type: str) -> List[dict]:
        """Split text into overlapping chunks"""
        chunks = []
        words = text.split()
        
        for i in range(0, len(words), self.chunk_size - self.chunk_overlap):
            chunk_words = words[i:i + self.chunk_size]
            chunk_text = " ".join(chunk_words)
            
            # Skip very small chunks
            if len(chunk_text.strip()) < 50:
                continue
            
            chunks.append({
                "text": chunk_text.strip(),
                "source": os.path.basename(source_file),
                "file_type": file_type,
                "chunk_id": len(chunks)
            })
        
        return chunks
    
    def get_supported_extensions(self) -> List[str]:
        """Get list of supported file extensions"""
        extensions = Config.ALLOWED_EXTENSIONS.copy()
        if not DOCX_AVAILABLE:
            extensions = [ext for ext in extensions if ext != '.docx']
        return extensions