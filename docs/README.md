# Repository Documentation

This directory contains comprehensive auto-generated documentation for the entire repository.

## Structure

- **manifest.json**: Metadata about this documentation build
- **index.md**: Main index with links to all sections
- **keywords.md**: Global A-Z keyword index
- **comprehensive_book.md**: Complete documentation book
- **verification_report.md**: Build verification and statistics
- **[folder]/**: Per-folder documentation
  - **index.md**: Folder contents index
  - **doc.md**: Folder narrative documentation
  - **sub.md**: Folder keyword summary
  - **[file]_docs.md**: Comprehensive file documentation
  - **[file]_kw.md**: File keyword index

## How to Use

1. Start with **index.md** for an overview
2. Browse **keywords.md** to find specific topics
3. Read **comprehensive_book.md** for a complete narrative
4. Navigate folder structures via **[folder]/index.md** files

## Regeneration

To regenerate or update this documentation:
```bash
python3 repo_book_gen.py --source . --out ./docs --resume
```

## Statistics

- Files scanned: 1050
- Docs created: 2735
- Words (estimated): 100380
- Bytes written: 2588771