#!/usr/bin/env python3
"""Append newly exported Apple Books titles to the curated website bookshelf."""
import argparse
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PRIVATE_DIR = Path.home() / "Library" / "Application Support" / "aleks-website"


def key(book):
    return tuple(
        ' '.join(unicodedata.normalize('NFKC', book[field]).casefold().split())
        for field in ('title', 'author')
    )


def read_books(path):
    books = json.loads(path.read_text(encoding='utf-8'))
    if not isinstance(books, list):
        raise ValueError(f'{path}: expected an array of books')
    for book in books:
        if not all(isinstance(book.get(field), str) and book[field].strip()
                   for field in ('title', 'author')):
            raise ValueError(f'{path}: every book needs a title and author')
    return books


def write_text(path, content):
    temporary = path.with_suffix(path.suffix + '.tmp')
    temporary.write_text(content, encoding='utf-8')
    temporary.replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('export', type=Path, nargs='?',
                        default=ROOT.parent / 'Apple Books - All Titles with Authors.json')
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()

    seen_path = PRIVATE_DIR / 'books-seen.json'
    seen = {key(book): book for book in read_books(seen_path)}
    ignored = {key(book) for book in read_books(PRIVATE_DIR / 'books-ignore.json')}
    exported = {key(book): book for book in read_books(args.export)}

    html_path = ROOT / 'index.html'
    html = html_path.read_text(encoding='utf-8')
    match = re.search(r'^const books = (\[.*\])$', html, re.MULTILINE)
    if not match:
        raise ValueError('Could not find the bookshelf in index.html')
    current = json.loads(match.group(1))
    retained = [book for book in current if key(book) not in ignored]
    existing = {key(book) for book in retained}
    additions = []
    for identity, book in exported.items():
        if identity not in seen and identity not in ignored and identity not in existing:
            additions.append({'title': book['title'].strip(),
                              'author': book['author'].strip(),
                              'subject': 'Uncategorized'})

    for book in additions:
        print(f"Add: {book['title']} — {book['author']}")
    print(f'{len(additions)} new, {len(current) - len(retained)} excluded, '
          f'{len(retained) + len(additions)} on bookshelf.')
    if args.dry_run:
        return
    if additions or retained != current:
        replacement = json.dumps(retained + additions, ensure_ascii=True)
        write_text(html_path, html[:match.start(1)] + replacement + html[match.end(1):])
    new_seen = {**seen, **exported}
    if new_seen != seen:
        write_text(seen_path, json.dumps(list(new_seen.values()), ensure_ascii=False, indent=2) + '\n')


if __name__ == '__main__':
    main()
