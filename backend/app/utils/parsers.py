import io
import logging
from pypdf import PdfReader

# Set up logging
logger = logging.getLogger("parsers")

try:
    import docx
    DOCX_AVAILABLE = True
except ImportError:
    DOCX_AVAILABLE = False
    logger.warning("python-docx is not installed, docx parsing will have fallback support.")

def parse_pdf(file_bytes: bytes) -> str:
    """Extract text from PDF file bytes."""
    try:
        pdf_file = io.BytesIO(file_bytes)
        reader = PdfReader(pdf_file)
        text = ""
        for i, page in enumerate(reader.pages):
            extracted = page.extract_text()
            if extracted:
                text += extracted + "\n"
        return text.strip()
    except Exception as e:
        logger.error(f"Error parsing PDF file: {e}")
        raise ValueError(f"Could not parse PDF file structure: {str(e)}")

def parse_docx(file_bytes: bytes) -> str:
    """Extract text from DOCX file bytes."""
    if not DOCX_AVAILABLE:
        # Simple text extraction fallback for DOCX if library fails
        try:
            return file_bytes.decode("utf-8", errors="ignore")
        except Exception as e:
            raise ValueError(f"DOCX library not available and raw text decoding failed: {e}")
            
    try:
        docx_file = io.BytesIO(file_bytes)
        doc = docx.Document(docx_file)
        text = []
        for paragraph in doc.paragraphs:
            if paragraph.text.strip():
                text.append(paragraph.text)
        for table in doc.tables:
            for row in table.rows:
                row_text = [cell.text.strip() for cell in row.cells if cell.text.strip()]
                if row_text:
                    text.append(" | ".join(row_text))
        return "\n".join(text).strip()
    except Exception as e:
        logger.error(f"Error parsing DOCX file: {e}")
        # Try raw fallback
        try:
            return file_bytes.decode("utf-8", errors="ignore")
        except Exception:
            raise ValueError(f"Could not parse DOCX file structure: {str(e)}")
