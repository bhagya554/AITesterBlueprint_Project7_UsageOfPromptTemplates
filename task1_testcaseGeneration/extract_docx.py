import zipfile
import xml.etree.ElementTree as ET
import os

def extract_text_from_docx(docx_path):
    document_xml = 'word/document.xml'
    try:
        with zipfile.ZipFile(docx_path, 'r') as zip_ref:
            xml_content = zip_ref.read(document_xml)
            tree = ET.fromstring(xml_content)
            
            # DOCX XML namespace
            namespace = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
            
            # Find all text elements
            texts = []
            for paragraph in tree.findall('.//w:p', namespace):
                paragraph_text = ""
                for run in paragraph.findall('.//w:r', namespace):
                    for t in run.findall('.//w:t', namespace):
                        if t.text:
                            paragraph_text += t.text
                if paragraph_text:
                    texts.append(paragraph_text)
            
            return "\n".join(texts)
    except Exception as e:
        return str(e)

if __name__ == "__main__":
    path = "Product Requirements Document (PRD) VWO.com.docx"
    print(extract_text_from_docx(path))
