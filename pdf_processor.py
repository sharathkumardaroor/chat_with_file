import PyPDF2
from typing import List
import os
from dotenv import load_dotenv

load_dotenv()

class PDFProcessor:
    def __init__(self):
        self.chunk_size = int(os.getenv("CHUNK_SIZE", 1000))
        self.chunk_overlap = int(os.getenv("CHUNK_OVERLAP", 200))
    
    def process_pdf(self, file_path: str) -> List[dict]:
        """Extract text from PDF and split into chunks"""
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text = ""
                
                # Extract text from all pages
                for page_num, page in enumerate(pdf_reader.pages):
                    page_text = page.extract_text()
                    text += f"\n--- Page {page_num + 1} ---\n{page_text}"
                
                # Split text into chunks
                chunks = self._split_text_into_chunks(text, file_path)
                return chunks
        
        except Exception as e:
            raise Exception(f"Error processing PDF: {str(e)}")
    
    def _split_text_into_chunks(self, text: str, source_file: str) -> List[dict]:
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
                "source": source_file,
                "chunk_id": len(chunks)
            })
        
        return chunks