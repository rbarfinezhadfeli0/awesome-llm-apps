#!/usr/bin/env python3
"""
Repo Book Generator - Phase 2
Global merges, comprehensive book, and verification
"""

import os
import json
import hashlib
import re
from pathlib import Path
from datetime import datetime
from collections import defaultdict

class RepoBookPhase2:
    def __init__(self, repo_root, docs_dir="docs"):
        self.repo_root = Path(repo_root).resolve()
        self.docs_dir = self.repo_root / docs_dir
        self.internal_dir = self.docs_dir / ".internal"
        self.progress_log = self.internal_dir / "progress_phase2.log"

        # Load manifest from Phase 1
        with open(self.docs_dir / "manifest.json", 'r') as f:
            self.manifest = json.load(f)

        self.all_keywords = defaultdict(list)  # keyword -> [(file, context)]
        self.all_folders = []
        self.broken_links = []
        self.stats = {
            "words_added": 0,
            "bytes_written": 0,
            "docs_created": 0
        }

    def log_progress(self, message):
        """Log progress"""
        timestamp = datetime.now().isoformat()
        log_entry = f"[{timestamp}] {message}\n"
        with open(self.progress_log, 'a') as f:
            f.write(log_entry)
        print(message)

    def get_all_folders(self):
        """Get all folders in docs directory"""
        folders = []
        for root, dirs, files in os.walk(self.docs_dir):
            root_path = Path(root)
            if '.internal' in root_path.parts:
                continue

            rel_path = root_path.relative_to(self.docs_dir)
            if str(rel_path) == '.':
                folders.append(Path('.'))
            else:
                folders.append(rel_path)

        return sorted(folders)

    def collect_keywords_from_folder(self, folder_path):
        """Collect all keywords from a folder and its immediate children"""
        if folder_path == Path('.'):
            doc_folder = self.docs_dir
        else:
            doc_folder = self.docs_dir / folder_path

        keywords = defaultdict(list)

        # Find all _kw.md files in this folder (not recursive)
        for kw_file in doc_folder.glob('*_kw.md'):
            try:
                with open(kw_file, 'r', encoding='utf-8') as f:
                    content = f.read()

                # Extract keywords using markdown headers
                kw_matches = re.finditer(r'^### `([^`]+)`', content, re.MULTILINE)
                for match in kw_matches:
                    keyword = match.group(1)
                    # Get context (next few lines)
                    start = match.end()
                    end = content.find('\n###', start)
                    if end == -1:
                        end = start + 200
                    context = content[start:end].strip()[:150]

                    keywords[keyword].append({
                        'file': kw_file.stem.replace('_kw', ''),
                        'context': context
                    })

            except Exception as e:
                self.log_progress(f"Error reading {kw_file}: {e}")

        return keywords

    def generate_folder_sub_md(self, folder_path):
        """Generate sub.md for a folder (merged keywords)"""
        keywords = self.collect_keywords_from_folder(folder_path)

        if folder_path == Path('.'):
            doc_folder = self.docs_dir
            folder_name = "Root"
        else:
            doc_folder = self.docs_dir / folder_path
            folder_name = str(folder_path)

        sub_parts = []
        sub_parts.append(f"# {folder_name} - Keyword Index\n\n")
        sub_parts.append(f"**Folder:** `{folder_path}`\n\n")
        sub_parts.append(f"**Total Keywords:** {len(keywords)}\n\n")

        # Group by letter
        grouped = defaultdict(list)
        for kw in keywords.keys():
            first_char = kw[0].upper() if kw else 'Z'
            grouped[first_char].append(kw)

        for letter in sorted(grouped.keys()):
            sub_parts.append(f"\n## {letter}\n\n")
            for kw in sorted(grouped[letter])[:100]:  # Limit to 100 per letter
                sub_parts.append(f"### `{kw}`\n\n")
                for info in keywords[kw][:5]:  # Limit to 5 files per keyword
                    sub_parts.append(f"- **File:** [{info['file']}](./{info['file']}_docs.md)\n")

                sub_parts.append("\n")

        content = ''.join(sub_parts)

        with open(doc_folder / "sub.md", 'w', encoding='utf-8') as f:
            f.write(content)

        self.stats['docs_created'] += 1
        self.stats['bytes_written'] += len(content)

        return keywords

    def build_global_keywords(self):
        """Build global keywords.md"""
        self.log_progress("Building global keywords index...")

        # Collect keywords from all folders
        all_kw_files = list(self.docs_dir.rglob('*_kw.md'))
        self.log_progress(f"Found {len(all_kw_files)} keyword files")

        global_keywords = defaultdict(list)

        for kw_file in all_kw_files:
            if '.internal' in kw_file.parts:
                continue

            try:
                with open(kw_file, 'r', encoding='utf-8') as f:
                    content = f.read()

                rel_path = kw_file.relative_to(self.docs_dir)
                file_name = kw_file.stem.replace('_kw', '')

                # Extract keywords
                kw_matches = re.finditer(r'^### `([^`]+)`', content, re.MULTILINE)
                for match in kw_matches:
                    keyword = match.group(1)
                    global_keywords[keyword].append({
                        'file': str(rel_path.parent / file_name),
                        'doc_link': str(rel_path.parent / f"{file_name}_docs.md")
                    })

            except Exception as e:
                self.log_progress(f"Error processing {kw_file}: {e}")

        # Build keywords.md
        kw_parts = []
        kw_parts.append("# Global Keyword Index\n\n")
        kw_parts.append(f"**Repository:** {self.manifest['repo_source']}\n\n")
        kw_parts.append(f"**Total Keywords:** {len(global_keywords)}\n\n")
        kw_parts.append("**Generated:** " + datetime.now().isoformat() + "\n\n")

        # Group by letter
        grouped = defaultdict(list)
        for kw in global_keywords.keys():
            first_char = kw[0].upper() if kw else 'Z'
            grouped[first_char].append(kw)

        # Table of contents
        kw_parts.append("## Table of Contents\n\n")
        for letter in sorted(grouped.keys()):
            kw_parts.append(f"- [{letter}](#{letter.lower()})\n")
        kw_parts.append("\n---\n\n")

        # Keywords by letter
        for letter in sorted(grouped.keys()):
            kw_parts.append(f"\n## {letter}\n\n")

            for kw in sorted(grouped[letter])[:200]:  # Limit to 200 per letter
                kw_parts.append(f"### `{kw}`\n\n")

                files = global_keywords[kw]
                kw_parts.append(f"Found in {len(files)} file(s):\n\n")

                for info in files[:10]:  # Limit to 10 files per keyword
                    kw_parts.append(f"- [{info['file']}]({info['doc_link']})\n")

                kw_parts.append("\n")

        content = ''.join(kw_parts)

        with open(self.docs_dir / "keywords.md", 'w', encoding='utf-8') as f:
            f.write(content)

        self.stats['docs_created'] += 1
        self.stats['bytes_written'] += len(content)
        self.stats['words_added'] += len(content.split())

        self.log_progress(f"Global keywords.md created ({len(content)} bytes)")

    def build_global_index(self):
        """Build global index.md"""
        self.log_progress("Building global index...")

        index_parts = []
        index_parts.append("# Repository Documentation Index\n\n")
        index_parts.append(f"**Repository:** {self.manifest['repo_source']}\n\n")
        index_parts.append(f"**Commit:** `{self.manifest['repo_fingerprint']}`\n\n")
        index_parts.append(f"**Files Scanned:** {self.manifest['file_count']}\n\n")
        index_parts.append(f"**Documentation Files:** {self.manifest.get('docs_created', 0)}\n\n")
        index_parts.append(f"**Generated:** {self.manifest['generated_at']}\n\n")

        index_parts.append("## Quick Links\n\n")
        index_parts.append("- [Global Keyword Index](./keywords.md)\n")
        index_parts.append("- [Comprehensive Book](./comprehensive_book.md)\n")
        index_parts.append("- [Verification Report](./verification_report.md)\n")
        index_parts.append("- [Manifest](./manifest.json)\n\n")

        index_parts.append("## Folder Structure\n\n")

        # Get all folders
        folders = self.get_all_folders()

        # Build tree structure
        index_parts.append("### Root\n\n")
        index_parts.append("- [Root Index](./index.md) (this file)\n")
        index_parts.append("- [Root Documentation](./doc.md)\n")
        index_parts.append("- [Root Keywords](./sub.md)\n\n")

        # Group folders by depth
        by_depth = defaultdict(list)
        for folder in folders:
            if folder == Path('.'):
                continue
            depth = len(folder.parts)
            by_depth[depth].append(folder)

        # Top-level folders
        if 1 in by_depth:
            index_parts.append("### Top-Level Folders\n\n")
            for folder in sorted(by_depth[1]):
                index_parts.append(f"- **{folder}/**\n")
                index_parts.append(f"  - [Index](./{folder}/index.md)\n")
                index_parts.append(f"  - [Documentation](./{folder}/doc.md)\n")
                index_parts.append(f"  - [Keywords](./{folder}/sub.md)\n")

        index_parts.append("\n### All Folders\n\n")
        for folder in sorted(folders):
            if folder == Path('.'):
                continue
            index_parts.append(f"- [{folder}/](./{folder}/index.md)\n")

        content = ''.join(index_parts)

        with open(self.docs_dir / "index.md", 'w', encoding='utf-8') as f:
            f.write(content)

        self.stats['docs_created'] += 1
        self.stats['bytes_written'] += len(content)

        self.log_progress(f"Global index.md created ({len(content)} bytes)")

    def build_comprehensive_book(self):
        """Build comprehensive_book.md"""
        self.log_progress("Building comprehensive book...")

        book_parts = []

        # Front matter
        book_parts.append("# Comprehensive Repository Documentation Book\n\n")
        book_parts.append(f"**Repository:** {self.manifest['repo_source']}\n\n")
        book_parts.append(f"**Commit:** `{self.manifest['repo_fingerprint']}`\n\n")
        book_parts.append(f"**Generated:** {datetime.now().isoformat()}\n\n")

        book_parts.append("---\n\n")

        # Introduction (from root doc.md)
        root_doc = self.docs_dir / "doc.md"
        if root_doc.exists():
            book_parts.append("# Introduction\n\n")
            with open(root_doc, 'r', encoding='utf-8') as f:
                book_parts.append(f.read())
            book_parts.append("\n\n---\n\n")

        # Get all folders and create chapters
        folders = self.get_all_folders()

        # Top-level folders become chapters
        top_level = [f for f in folders if len(f.parts) == 1]

        self.log_progress(f"Creating {len(top_level)} chapters...")

        for i, folder in enumerate(sorted(top_level), 1):
            book_parts.append(f"\n# Chapter {i}: {folder}\n\n")

            # Add folder doc.md
            folder_doc = self.docs_dir / folder / "doc.md"
            if folder_doc.exists():
                try:
                    with open(folder_doc, 'r', encoding='utf-8') as f:
                        content = f.read()
                        # Skip the title (already added)
                        lines = content.split('\n')
                        content = '\n'.join(lines[1:]) if lines else content
                        book_parts.append(content)
                        book_parts.append("\n\n")
                except Exception as e:
                    self.log_progress(f"Error reading {folder_doc}: {e}")

            # Add summary of files in this folder (limit to prevent huge file)
            folder_index = self.docs_dir / folder / "index.md"
            if folder_index.exists():
                try:
                    with open(folder_index, 'r', encoding='utf-8') as f:
                        content = f.read()
                        book_parts.append("## Files\n\n")
                        book_parts.append(content)
                        book_parts.append("\n\n")
                except Exception as e:
                    self.log_progress(f"Error reading {folder_index}: {e}")

            book_parts.append("---\n\n")

            # Check if we're getting too large (limit to ~50MB)
            current_size = sum(len(p) for p in book_parts)
            if current_size > 50_000_000:
                book_parts.append("\n\n*Book truncated due to size limits. See individual folder documentation for complete details.*\n")
                break

        # Write in chunks to avoid memory issues
        self.log_progress("Writing comprehensive book...")

        book_file = self.docs_dir / "comprehensive_book.md"
        with open(book_file, 'w', encoding='utf-8') as f:
            for part in book_parts:
                f.write(part)

        file_size = book_file.stat().st_size
        self.stats['docs_created'] += 1
        self.stats['bytes_written'] += file_size

        self.log_progress(f"Comprehensive book created ({file_size / 1024 / 1024:.2f} MB)")

    def validate_links(self):
        """Validate all links in documentation"""
        self.log_progress("Validating links...")

        broken_links = []
        checked = 0

        # Find all markdown files
        for md_file in self.docs_dir.rglob('*.md'):
            if '.internal' in md_file.parts:
                continue

            try:
                with open(md_file, 'r', encoding='utf-8') as f:
                    content = f.read()

                # Find markdown links
                links = re.findall(r'\[([^\]]+)\]\(([^\)]+)\)', content)

                for link_text, link_url in links:
                    checked += 1

                    # Skip external links
                    if link_url.startswith('http'):
                        continue

                    # Skip anchors
                    if link_url.startswith('#'):
                        continue

                    # Resolve relative link
                    target = (md_file.parent / link_url).resolve()

                    if not target.exists():
                        broken_links.append({
                            'source': str(md_file.relative_to(self.docs_dir)),
                            'link_text': link_text,
                            'link_url': link_url,
                            'target': str(target.relative_to(self.docs_dir)) if target else link_url
                        })

            except Exception as e:
                self.log_progress(f"Error validating {md_file}: {e}")

        self.log_progress(f"Checked {checked} links, found {len(broken_links)} broken")
        self.broken_links = broken_links

    def create_verification_report(self):
        """Create verification_report.md"""
        self.log_progress("Creating verification report...")

        report_parts = []
        report_parts.append("# Documentation Verification Report\n\n")
        report_parts.append(f"**Generated:** {datetime.now().isoformat()}\n\n")

        # Summary
        report_parts.append("## Summary\n\n")
        report_parts.append(f"- **Files Scanned:** {self.manifest['file_count']}\n")
        report_parts.append(f"- **Text Files:** {self.manifest['text_files']}\n")
        report_parts.append(f"- **Binary Files:** {self.manifest['binary_files']}\n")
        report_parts.append(f"- **Documentation Files Created:** {self.manifest.get('docs_created', 0)}\n")
        report_parts.append(f"- **Links Checked:** {len(self.broken_links) if hasattr(self, 'broken_links') else 0}\n\n")

        # Broken links
        report_parts.append("## Link Validation\n\n")
        if self.broken_links:
            report_parts.append(f"**Broken Links Found:** {len(self.broken_links)}\n\n")
            for link in self.broken_links[:100]:  # Limit to 100
                report_parts.append(f"- **Source:** `{link['source']}`\n")
                report_parts.append(f"  - **Link:** `{link['link_url']}`\n")
                report_parts.append(f"  - **Text:** {link['link_text']}\n\n")
        else:
            report_parts.append("✅ No broken links found!\n\n")

        # Binary files
        report_parts.append("## Binary Files\n\n")
        report_parts.append(f"Total binary files: {self.manifest['binary_files']}\n\n")
        report_parts.append("Binary files have metadata documentation only.\n\n")

        # Verification checks
        report_parts.append("## Verification Checks\n\n")

        checks = [
            ("manifest.json exists", (self.docs_dir / "manifest.json").exists()),
            ("index.md exists", (self.docs_dir / "index.md").exists()),
            ("keywords.md exists", (self.docs_dir / "keywords.md").exists()),
            ("comprehensive_book.md exists", (self.docs_dir / "comprehensive_book.md").exists()),
            ("Root doc.md exists", (self.docs_dir / "doc.md").exists()),
            ("Root index.md exists", (self.docs_dir / "index.md").exists()),
        ]

        for check_name, passed in checks:
            status = "✅" if passed else "❌"
            report_parts.append(f"{status} {check_name}\n")

        report_parts.append("\n")

        content = ''.join(report_parts)

        with open(self.docs_dir / "verification_report.md", 'w', encoding='utf-8') as f:
            f.write(content)

        self.stats['docs_created'] += 1
        self.stats['bytes_written'] += len(content)

        self.log_progress("Verification report created")

    def compute_checksums(self):
        """Compute SHA256 checksums for all documentation files"""
        self.log_progress("Computing checksums...")

        checksums = {}

        for md_file in self.docs_dir.rglob('*.md'):
            if '.internal' in md_file.parts:
                continue

            try:
                with open(md_file, 'rb') as f:
                    file_hash = hashlib.sha256(f.read()).hexdigest()

                rel_path = str(md_file.relative_to(self.docs_dir))
                checksums[rel_path] = file_hash

            except Exception as e:
                self.log_progress(f"Error hashing {md_file}: {e}")

        self.log_progress(f"Computed {len(checksums)} checksums")
        return checksums

    def finalize_manifest(self):
        """Update manifest with final statistics and checksums"""
        self.log_progress("Finalizing manifest...")

        checksums = self.compute_checksums()

        self.manifest.update({
            "phase2_completed_at": datetime.now().isoformat(),
            "total_docs_created": self.manifest.get('docs_created', 0) + self.stats['docs_created'],
            "checksums": checksums,
            "verification": {
                "broken_links": len(self.broken_links),
                "total_checksums": len(checksums)
            }
        })

        with open(self.docs_dir / "manifest.json", 'w') as f:
            json.dump(self.manifest, f, indent=2)

        self.log_progress("Manifest updated")

    def create_readme(self):
        """Create docs/README.md"""
        self.log_progress("Creating README...")

        readme_parts = []
        readme_parts.append("# Repository Documentation\n\n")
        readme_parts.append(f"**Repository:** {self.manifest['repo_source']}\n\n")
        readme_parts.append(f"**Generated:** {self.manifest['generated_at']}\n\n")

        readme_parts.append("## Overview\n\n")
        readme_parts.append("This directory contains comprehensive auto-generated documentation for the entire repository.\n\n")

        readme_parts.append("## Organization\n\n")
        readme_parts.append("The documentation is organized as a mirror of the repository structure:\n\n")
        readme_parts.append("- Each **file** has corresponding `<filename>_docs.md` and `<filename>_kw.md` files\n")
        readme_parts.append("- Each **folder** has `index.md`, `doc.md`, and `sub.md` files\n\n")

        readme_parts.append("### Key Files\n\n")
        readme_parts.append("- **[index.md](./index.md)** - Root index with links to all documentation\n")
        readme_parts.append("- **[keywords.md](./keywords.md)** - Global A-Z keyword index\n")
        readme_parts.append("- **[comprehensive_book.md](./comprehensive_book.md)** - Complete stitched documentation book\n")
        readme_parts.append("- **[verification_report.md](./verification_report.md)** - Validation and verification results\n")
        readme_parts.append("- **[manifest.json](./manifest.json)** - Metadata and checksums\n\n")

        readme_parts.append("## File Types\n\n")
        readme_parts.append("### Per-File Documentation\n\n")
        readme_parts.append("- **`*_docs.md`** - Complete documentation including:\n")
        readme_parts.append("  - Source code\n")
        readme_parts.append("  - Overview and analysis\n")
        readme_parts.append("  - Dependencies\n")
        readme_parts.append("  - Security/performance notes\n")
        readme_parts.append("  - Related files\n\n")
        readme_parts.append("- **`*_kw.md`** - Keyword index for the file\n\n")

        readme_parts.append("### Per-Folder Documentation\n\n")
        readme_parts.append("- **`index.md`** - Lists all files and subfolders\n")
        readme_parts.append("- **`doc.md`** - Narrative documentation about the folder's purpose\n")
        readme_parts.append("- **`sub.md`** - Merged keyword index from all files in folder\n\n")

        readme_parts.append("## How to Use\n\n")
        readme_parts.append("1. **Start with [index.md](./index.md)** to get an overview\n")
        readme_parts.append("2. **Browse by folder** using folder `index.md` files\n")
        readme_parts.append("3. **Search keywords** in [keywords.md](./keywords.md)\n")
        readme_parts.append("4. **Read the book** in [comprehensive_book.md](./comprehensive_book.md)\n\n")

        readme_parts.append("## Statistics\n\n")
        readme_parts.append(f"- **Repository Files:** {self.manifest['file_count']}\n")
        readme_parts.append(f"- **Documentation Files:** {self.manifest.get('total_docs_created', 0)}\n")
        readme_parts.append(f"- **Folders Documented:** {self.manifest.get('folders', 0)}\n\n")

        readme_parts.append("## Regeneration\n\n")
        readme_parts.append("To regenerate or update documentation:\n\n")
        readme_parts.append("```bash\n")
        readme_parts.append("# Phase 1: Generate per-file documentation\n")
        readme_parts.append("python3 docs/.internal/repo_book_generator.py .\n\n")
        readme_parts.append("# Phase 2: Build global indexes and book\n")
        readme_parts.append("python3 docs/.internal/repo_book_phase2.py .\n")
        readme_parts.append("```\n\n")

        readme_parts.append("## Generator\n\n")
        readme_parts.append(f"- **Version:** {self.manifest.get('generator_version', '1.0.0')}\n")
        readme_parts.append(f"- **Commit:** `{self.manifest['repo_fingerprint']}`\n")

        content = ''.join(readme_parts)

        with open(self.docs_dir / "README.md", 'w', encoding='utf-8') as f:
            f.write(content)

        self.stats['docs_created'] += 1
        self.stats['bytes_written'] += len(content)

        self.log_progress("README.md created")

    def run(self):
        """Run Phase 2 processing"""
        self.log_progress("=" * 60)
        self.log_progress("Starting Phase 2: Global Merges")
        self.log_progress("=" * 60)

        # Step 1: Generate folder sub.md files
        self.log_progress("\n[1/7] Generating folder sub.md files...")
        folders = self.get_all_folders()
        for i, folder in enumerate(folders, 1):
            if i % 20 == 0:
                self.log_progress(f"  Progress: {i}/{len(folders)}")
            self.generate_folder_sub_md(folder)

        # Step 2: Build global keywords.md
        self.log_progress("\n[2/7] Building global keywords.md...")
        self.build_global_keywords()

        # Step 3: Build global index.md
        self.log_progress("\n[3/7] Building global index.md...")
        self.build_global_index()

        # Step 4: Build comprehensive book
        self.log_progress("\n[4/7] Building comprehensive_book.md...")
        self.build_comprehensive_book()

        # Step 5: Validate links
        self.log_progress("\n[5/7] Validating links...")
        self.validate_links()

        # Step 6: Create verification report
        self.log_progress("\n[6/7] Creating verification report...")
        self.create_verification_report()

        # Step 7: Finalize manifest and create README
        self.log_progress("\n[7/7] Finalizing...")
        self.finalize_manifest()
        self.create_readme()

        self.log_progress("\n" + "=" * 60)
        self.log_progress("Phase 2 Complete!")
        self.log_progress("=" * 60)

        return self.manifest

if __name__ == "__main__":
    import sys
    repo_path = sys.argv[1] if len(sys.argv) > 1 else "."
    phase2 = RepoBookPhase2(repo_path)
    manifest = phase2.run()

    print("\n" + json.dumps({
        "phase": 2,
        "docs_created": phase2.stats['docs_created'],
        "bytes_written": phase2.stats['bytes_written'],
        "words_added": phase2.stats['words_added'],
        "broken_links": len(phase2.broken_links)
    }, indent=2))
