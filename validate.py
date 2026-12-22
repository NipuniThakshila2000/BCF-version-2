from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

root = Path(__file__).parent

class References(HTMLParser):
    def __init__(self):
        super().__init__()
        self.references = []
    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        for key in ('href', 'src'):
            if key in data:
                self.references.append((tag, key, data[key]))

errors = []
pages = [root / 'index.html'] + list(root.glob('*/index.html'))
for page in pages:
    parser = References()
    parser.feed(page.read_text(encoding='utf-8'))
    for tag, key, ref in parser.references:
        if ref.startswith(('mailto:', 'http:', 'https:', '#', 'tel:')):
            continue
        path = unquote(urlsplit(ref).path)
        target = (root / path.lstrip('/')) if path.startswith('/') else (page.parent / path)
        if not target.exists():
            errors.append(f'{page.relative_to(root)}: missing {key}={ref}')
        elif key == 'href' and target.is_dir():
            errors.append(f'{page.relative_to(root)}: directory link requires index.html: {ref}')
for error in errors:
    print(error)
print(f'Checked {len(pages)} pages; {len(errors)} missing references')
raise SystemExit(bool(errors))
