import os
from docx import Document
import time

def create_doc(topic, content):
    os.makedirs("output", exist_ok=True)

    doc = Document()
    doc.add_heading(topic, 0)

    for line in content.split('\n'):
        if line.strip():
            doc.add_paragraph(line)

    filename = f"{topic.replace(' ', '_')}_{int(time.time())}.docx"
    file_path = os.path.join("output", filename)

    doc.save(file_path)

    return file_path