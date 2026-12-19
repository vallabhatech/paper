"""Check the anonymous Springer PDF with Poppler (no Python dependencies)."""
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parents[1]
folder = root / 'Springer_Nature_LaTeX_Template'
pdf = folder / 'sn-article.pdf'
log = (folder / 'sn-article.log').read_text(errors='replace')
if re.search(r'undefined (references|citations)|Citation .* undefined|Reference .* undefined|Overfull \\[hv]box', log):
    raise SystemExit('Unresolved references/citations or overflowing content in Springer PDF')
info = subprocess.check_output(['pdfinfo', str(pdf)], text=True)
pages = int(re.search(r'^Pages:\s+(\d+)', info, re.M).group(1))
if not 1 <= pages <= 10:
    raise SystemExit(f'Expected at most 10 pages; found {pages}')
if pdf.stat().st_size > 10_000_000:
    raise SystemExit('PDF exceeds the CMT 10 MB upload limit')
author = re.search(r'^Author:[ \t]*(.*)$', info, re.M)
if author and author.group(1).strip():
    raise SystemExit('PDF author metadata must be empty')
text = subprocess.check_output(['pdftotext', str(pdf), '-'], text=True)
for identity in ('Harivallabha', 'Surishetty', 'Shruthi', 'Sohan', 'Bhavani', 'CVR College', '@gmail.com', 'vallabhatech'):
    if identity.lower() in text.lower():
        raise SystemExit(f'Author identity found in review PDF: {identity}')
for section in ('Introduction', 'Related Work', 'Methodology', 'Experimental Setup', 'Results and Discussion', 'Conclusion', 'References'):
    if section not in text:
        raise SystemExit(f'Missing manuscript section: {section}')
print(f'Springer PDF verified: {pages} pages, {pdf.stat().st_size:,} bytes; anonymous and references resolved.')
