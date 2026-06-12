# Convert non-ASCII characters in HTML files to Unicode entities
import pathlib, re

for html_filename in [p.stem for p in pathlib.Path('.').glob('*.html') if not p.name.endswith('_hexed.html')]:
    with open(file=f'{html_filename}.html', mode='r', encoding='utf-8') as f, open(file=f'{html_filename}_hexed.html', mode='w', encoding='utf-8') as out:
        for line in f.readlines():
            out.write(''.join(f'&#x{ord(character):X};' if ord(character) > 127 else character for character in re.sub(r'[\u200B\u200C\u200D\uFEFF\u2060\u180E]+', '', line.rstrip())) + '\n')
