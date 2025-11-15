# Repository Documentation

**Repository:** http://local_proxy@127.0.0.1:46582/git/rbarfinezhadfeli0/awesome-llm-apps

**Generated:** 2025-11-15T12:55:41.253695

## Overview

This directory contains comprehensive auto-generated documentation for the entire repository.

## Organization

The documentation is organized as a mirror of the repository structure:

- Each **file** has corresponding `<filename>_docs.md` and `<filename>_kw.md` files
- Each **folder** has `index.md`, `doc.md`, and `sub.md` files

### Key Files

- **[index.md](./index.md)** - Root index with links to all documentation
- **[keywords.md](./keywords.md)** - Global A-Z keyword index
- **[comprehensive_book.md](./comprehensive_book.md)** - Complete stitched documentation book
- **[verification_report.md](./verification_report.md)** - Validation and verification results
- **[manifest.json](./manifest.json)** - Metadata and checksums

## File Types

### Per-File Documentation

- **`*_docs.md`** - Complete documentation including:
  - Source code
  - Overview and analysis
  - Dependencies
  - Security/performance notes
  - Related files

- **`*_kw.md`** - Keyword index for the file

### Per-Folder Documentation

- **`index.md`** - Lists all files and subfolders
- **`doc.md`** - Narrative documentation about the folder's purpose
- **`sub.md`** - Merged keyword index from all files in folder

## How to Use

1. **Start with [index.md](./index.md)** to get an overview
2. **Browse by folder** using folder `index.md` files
3. **Search keywords** in [keywords.md](./keywords.md)
4. **Read the book** in [comprehensive_book.md](./comprehensive_book.md)

## Statistics

- **Repository Files:** 1016
- **Documentation Files:** 292
- **Folders Documented:** 285

## Regeneration

To regenerate or update documentation:

```bash
# Phase 1: Generate per-file documentation
python3 docs/.internal/repo_book_generator.py .

# Phase 2: Build global indexes and book
python3 docs/.internal/repo_book_phase2.py .
```

## Generator

- **Version:** 1.0.0
- **Commit:** `a7b7c64015bab06a51b47bcc609d06ef2545f952`
