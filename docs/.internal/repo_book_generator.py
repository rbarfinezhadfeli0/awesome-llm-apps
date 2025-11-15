#!/usr/bin/env python3
"""
World's Best Repo Book Generator and Index Builder
Generates comprehensive documentation for any repository.
"""

import os
import json
import hashlib
import mimetypes
import re
from pathlib import Path
from datetime import datetime
from collections import defaultdict
import subprocess

class RepoBookGenerator:
    def __init__(self, repo_root, docs_dir="docs"):
        self.repo_root = Path(repo_root).resolve()
        self.docs_dir = self.repo_root / docs_dir
        self.internal_dir = self.docs_dir / ".internal"
        self.progress_log = self.internal_dir / "progress.log"
        self.checkpoint_file = self.internal_dir / "checkpoint.json"

        # Stats
        self.stats = {
            "files_scanned": 0,
            "docs_created": 0,
            "words_estimated": 0,
            "bytes_written": 0,
            "errors": [],
            "skipped_files": [],
            "binary_files": []
        }

        # File classification
        self.text_files = []
        self.binary_files = []
        self.large_files = []
        self.all_files = []
        self.folders = set()

        # Binary file extensions
        self.binary_extensions = {
            '.png', '.jpg', '.jpeg', '.gif', '.bmp', '.ico', '.svg',
            '.pdf', '.zip', '.tar', '.gz', '.bz2', '.xz', '.7z',
            '.exe', '.dll', '.so', '.dylib', '.a', '.o',
            '.mp3', '.mp4', '.avi', '.mov', '.wav',
            '.pyc', '.pyo', '.class', '.jar',
            '.woff', '.woff2', '.ttf', '.eot', '.otf'
        }

    def log_progress(self, message):
        """Log progress to file and print"""
        timestamp = datetime.now().isoformat()
        log_entry = f"[{timestamp}] {message}\n"
        with open(self.progress_log, 'a') as f:
            f.write(log_entry)
        print(message)

    def get_repo_fingerprint(self):
        """Get repository fingerprint (git SHA or file hash)"""
        try:
            result = subprocess.run(
                ['git', 'rev-parse', 'HEAD'],
                cwd=self.repo_root,
                capture_output=True,
                text=True
            )
            if result.returncode == 0:
                return result.stdout.strip()
        except:
            pass

        # Fallback: hash of file list
        files_str = '\n'.join(sorted([str(f) for f in self.all_files]))
        return hashlib.sha256(files_str.encode()).hexdigest()

    def get_repo_source(self):
        """Get repository source URL"""
        try:
            result = subprocess.run(
                ['git', 'remote', 'get-url', 'origin'],
                cwd=self.repo_root,
                capture_output=True,
                text=True
            )
            if result.returncode == 0:
                return result.stdout.strip()
        except:
            pass
        return str(self.repo_root)

    def is_binary_file(self, filepath):
        """Check if file is binary"""
        # Check extension first
        if filepath.suffix.lower() in self.binary_extensions:
            return True

        # Try to read first 8KB and check for null bytes
        try:
            with open(filepath, 'rb') as f:
                chunk = f.read(8192)
                if b'\x00' in chunk:
                    return True
        except:
            return True

        return False

    def scan_repository(self):
        """Scan repository and classify files"""
        self.log_progress("Starting repository scan...")

        for root, dirs, files in os.walk(self.repo_root):
            # Skip .git and docs directories
            dirs[:] = [d for d in dirs if d not in ['.git', 'docs']]

            root_path = Path(root)
            rel_root = root_path.relative_to(self.repo_root)

            # Track folders
            if str(rel_root) != '.':
                self.folders.add(rel_root)

            for filename in files:
                filepath = root_path / filename
                rel_path = filepath.relative_to(self.repo_root)

                self.all_files.append(rel_path)
                self.stats['files_scanned'] += 1

                # Classify file
                file_size = filepath.stat().st_size

                if file_size > 100 * 1024 * 1024:  # > 100MB
                    self.large_files.append(rel_path)
                    self.stats['skipped_files'].append({
                        'file': str(rel_path),
                        'reason': 'Too large (>100MB)',
                        'size': file_size
                    })
                elif self.is_binary_file(filepath):
                    self.binary_files.append(rel_path)
                    self.stats['binary_files'].append(str(rel_path))
                else:
                    self.text_files.append(rel_path)

        self.log_progress(f"Scan complete: {self.stats['files_scanned']} files found")
        self.log_progress(f"  - Text files: {len(self.text_files)}")
        self.log_progress(f"  - Binary files: {len(self.binary_files)}")
        self.log_progress(f"  - Large files: {len(self.large_files)}")
        self.log_progress(f"  - Folders: {len(self.folders)}")

    def save_checkpoint(self, last_processed_file=None):
        """Save checkpoint for resumability"""
        checkpoint = {
            'last_processed_file': str(last_processed_file) if last_processed_file else None,
            'timestamp': datetime.now().isoformat(),
            'stats': self.stats
        }
        with open(self.checkpoint_file, 'w') as f:
            json.dump(checkpoint, f, indent=2)

    def extract_keywords(self, content, filepath):
        """Extract keywords from file content"""
        keywords = set()

        # Extract identifiers (function names, class names, variables)
        # Python patterns
        keywords.update(re.findall(r'def\s+(\w+)', content))
        keywords.update(re.findall(r'class\s+(\w+)', content))
        keywords.update(re.findall(r'import\s+([\w.]+)', content))
        keywords.update(re.findall(r'from\s+([\w.]+)', content))

        # JavaScript/TypeScript patterns
        keywords.update(re.findall(r'function\s+(\w+)', content))
        keywords.update(re.findall(r'const\s+(\w+)', content))
        keywords.update(re.findall(r'let\s+(\w+)', content))
        keywords.update(re.findall(r'var\s+(\w+)', content))

        # API endpoints
        keywords.update(re.findall(r'["\']/([\w/-]+)["\']', content))

        # Common patterns (camelCase, snake_case identifiers)
        keywords.update(re.findall(r'\b([a-z_][a-z0-9_]{2,})\b', content.lower()))
        keywords.update(re.findall(r'\b([A-Z][a-zA-Z0-9]+)\b', content))

        # Filter out common words and too short keywords
        stopwords = {'the', 'and', 'for', 'with', 'from', 'import', 'return', 'if', 'else', 'true', 'false', 'none', 'null'}
        keywords = {k for k in keywords if len(k) > 2 and k.lower() not in stopwords}

        return sorted(keywords)[:500]  # Limit to top 500

    def estimate_word_count(self, content):
        """Estimate word count"""
        return len(re.findall(r'\b\w+\b', content))

    def safe_read_file(self, filepath):
        """Safely read file content"""
        try:
            with open(self.repo_root / filepath, 'r', encoding='utf-8', errors='ignore') as f:
                return f.read()
        except Exception as e:
            self.stats['errors'].append({
                'file': str(filepath),
                'error': str(e),
                'type': 'read_error'
            })
            return None

    def get_file_info(self, filepath):
        """Get file metadata"""
        full_path = self.repo_root / filepath
        stat = full_path.stat()

        return {
            'path': str(filepath),
            'size': stat.st_size,
            'modified': datetime.fromtimestamp(stat.st_mtime).isoformat(),
            'extension': filepath.suffix,
            'name': filepath.name
        }

    def generate_file_docs(self, filepath, content):
        """Generate comprehensive documentation for a single file"""
        file_info = self.get_file_info(filepath)

        doc_parts = []

        # Header
        doc_parts.append(f"# {filepath.name} Documentation\n")
        doc_parts.append(f"**File Path:** `{filepath}`\n")
        doc_parts.append(f"**Size:** {file_info['size']} bytes\n")
        doc_parts.append(f"**Last Modified:** {file_info['modified']}\n")
        doc_parts.append(f"**Extension:** `{file_info['extension']}`\n\n")

        # Table of Contents
        doc_parts.append("## Table of Contents\n")
        doc_parts.append("1. [File Metadata](#file-metadata)\n")
        doc_parts.append("2. [Source Code](#source-code)\n")
        doc_parts.append("3. [Overview](#overview)\n")
        doc_parts.append("4. [Detailed Analysis](#detailed-analysis)\n")
        doc_parts.append("5. [Dependencies](#dependencies)\n")
        doc_parts.append("6. [Security & Performance](#security--performance)\n")
        doc_parts.append("7. [Related Files](#related-files)\n\n")

        # File Metadata
        doc_parts.append("## File Metadata\n")
        doc_parts.append(f"- **Type:** {self.get_file_type_description(filepath)}\n")
        doc_parts.append(f"- **Lines:** {len(content.splitlines())}\n")
        doc_parts.append(f"- **Characters:** {len(content)}\n\n")

        # Source Code
        doc_parts.append("## Source Code\n")
        lang = self.get_language_for_file(filepath)

        # If file is too large, truncate but note it
        if len(content) > 500000:  # > 500KB
            doc_parts.append(f"*Note: File is large ({len(content)} characters). Showing first 100,000 characters.*\n\n")
            doc_parts.append(f"```{lang}\n{content[:100000]}\n...\n```\n\n")
        else:
            doc_parts.append(f"```{lang}\n{content}\n```\n\n")

        # Overview
        doc_parts.append("## Overview\n")
        doc_parts.append(self.generate_overview(filepath, content))
        doc_parts.append("\n\n")

        # Detailed Analysis
        doc_parts.append("## Detailed Analysis\n")
        doc_parts.append(self.generate_detailed_analysis(filepath, content))
        doc_parts.append("\n\n")

        # Dependencies
        doc_parts.append("## Dependencies\n")
        doc_parts.append(self.extract_dependencies(filepath, content))
        doc_parts.append("\n\n")

        # Security & Performance
        doc_parts.append("## Security & Performance\n")
        doc_parts.append(self.analyze_security_performance(filepath, content))
        doc_parts.append("\n\n")

        # Related Files
        doc_parts.append("## Related Files\n")
        doc_parts.append(self.find_related_files(filepath, content))
        doc_parts.append("\n")

        return ''.join(doc_parts)

    def get_file_type_description(self, filepath):
        """Get human-readable file type description"""
        ext = filepath.suffix.lower()
        type_map = {
            '.py': 'Python Script',
            '.js': 'JavaScript',
            '.ts': 'TypeScript',
            '.jsx': 'React JSX',
            '.tsx': 'React TSX',
            '.md': 'Markdown Documentation',
            '.txt': 'Text File',
            '.json': 'JSON Configuration',
            '.yaml': 'YAML Configuration',
            '.yml': 'YAML Configuration',
            '.xml': 'XML File',
            '.html': 'HTML File',
            '.css': 'CSS Stylesheet',
            '.sh': 'Shell Script',
            '.bash': 'Bash Script',
            '.sql': 'SQL Script',
            '.r': 'R Script',
            '.ipynb': 'Jupyter Notebook'
        }
        return type_map.get(ext, f'{ext[1:].upper()} File' if ext else 'Unknown File Type')

    def get_language_for_file(self, filepath):
        """Get language identifier for code blocks"""
        ext = filepath.suffix.lower()
        lang_map = {
            '.py': 'python',
            '.js': 'javascript',
            '.ts': 'typescript',
            '.jsx': 'jsx',
            '.tsx': 'tsx',
            '.md': 'markdown',
            '.json': 'json',
            '.yaml': 'yaml',
            '.yml': 'yaml',
            '.xml': 'xml',
            '.html': 'html',
            '.css': 'css',
            '.sh': 'bash',
            '.bash': 'bash',
            '.sql': 'sql',
            '.r': 'r'
        }
        return lang_map.get(ext, '')

    def generate_overview(self, filepath, content):
        """Generate high-level overview"""
        lines = content.splitlines()
        overview_parts = []

        # Extract docstrings or comments at the top
        if filepath.suffix == '.py':
            # Look for module docstring
            for i, line in enumerate(lines[:20]):
                if '"""' in line or "'''" in line:
                    # Found docstring
                    quote = '"""' if '"""' in line else "'''"
                    docstring = []
                    if line.count(quote) >= 2:
                        # Single-line docstring
                        docstring.append(line.split(quote)[1])
                    else:
                        # Multi-line docstring
                        in_docstring = True
                        for j in range(i, min(i + 30, len(lines))):
                            if j > i and quote in lines[j]:
                                docstring.append(lines[j].split(quote)[0])
                                break
                            if j > i:
                                docstring.append(lines[j])
                    if docstring:
                        overview_parts.append('\n'.join(docstring))
                        break

        # Count key elements
        if filepath.suffix == '.py':
            functions = re.findall(r'def\s+(\w+)', content)
            classes = re.findall(r'class\s+(\w+)', content)
            imports = re.findall(r'^import\s+|^from\s+', content, re.MULTILINE)

            overview_parts.append(f"\nThis Python file contains:")
            overview_parts.append(f"- {len(classes)} class(es)")
            overview_parts.append(f"- {len(functions)} function(s)")
            overview_parts.append(f"- {len(imports)} import statement(s)")

        elif filepath.suffix in ['.js', '.ts', '.jsx', '.tsx']:
            functions = len(re.findall(r'function\s+\w+', content))
            arrow_funcs = len(re.findall(r'const\s+\w+\s*=\s*\(', content))
            classes = len(re.findall(r'class\s+\w+', content))
            imports = len(re.findall(r'^import\s+', content, re.MULTILINE))

            overview_parts.append(f"\nThis JavaScript/TypeScript file contains:")
            overview_parts.append(f"- {classes} class(es)")
            overview_parts.append(f"- {functions} function(s)")
            overview_parts.append(f"- {arrow_funcs} arrow function(s)")
            overview_parts.append(f"- {imports} import statement(s)")

        elif filepath.suffix == '.md':
            headings = re.findall(r'^#+\s+(.+)$', content, re.MULTILINE)
            links = re.findall(r'\[([^\]]+)\]\([^\)]+\)', content)

            overview_parts.append(f"\nThis Markdown document contains:")
            overview_parts.append(f"- {len(headings)} heading(s)")
            overview_parts.append(f"- {len(links)} link(s)")

        if not overview_parts:
            overview_parts.append(f"A {self.get_file_type_description(filepath).lower()} with {len(lines)} lines.")

        return '\n'.join(overview_parts)

    def generate_detailed_analysis(self, filepath, content):
        """Generate detailed code analysis"""
        analysis_parts = []

        if filepath.suffix == '.py':
            # Analyze Python code
            classes = re.finditer(r'class\s+(\w+)(\([^)]*\))?:', content)
            for match in classes:
                class_name = match.group(1)
                analysis_parts.append(f"\n### Class: `{class_name}`\n")
                # Find methods in this class (simplified)
                class_start = match.end()
                # Look for methods
                methods = re.findall(r'\n    def\s+(\w+)\([^)]*\):', content[class_start:class_start+5000])
                if methods:
                    analysis_parts.append(f"Methods: {', '.join([f'`{m}`' for m in methods[:10]])}\n")

            # Analyze top-level functions
            functions = re.finditer(r'^def\s+(\w+)\(([^)]*)\):', content, re.MULTILINE)
            func_list = []
            for match in functions:
                func_name = match.group(1)
                params = match.group(2)
                func_list.append(f"- **`{func_name}({params})`**")

            if func_list:
                analysis_parts.append(f"\n### Top-Level Functions\n")
                analysis_parts.append('\n'.join(func_list[:20]))  # Limit to 20

        elif filepath.suffix == '.md':
            # Analyze markdown structure
            headings = re.findall(r'^(#+)\s+(.+)$', content, re.MULTILINE)
            if headings:
                analysis_parts.append("\n### Document Structure\n")
                for level, title in headings[:30]:
                    indent = '  ' * (len(level) - 1)
                    analysis_parts.append(f"{indent}- {title}\n")

        elif filepath.suffix == '.json':
            # Analyze JSON structure
            try:
                data = json.loads(content)
                analysis_parts.append(f"\n### JSON Structure\n")
                analysis_parts.append(f"Top-level keys: {', '.join([f'`{k}`' for k in list(data.keys())[:20]])}\n")
            except:
                analysis_parts.append("\n*JSON parsing failed*\n")

        if not analysis_parts:
            analysis_parts.append("*Detailed analysis not available for this file type.*")

        return ''.join(analysis_parts)

    def extract_dependencies(self, filepath, content):
        """Extract file dependencies"""
        deps = []

        if filepath.suffix == '.py':
            imports = re.findall(r'^import\s+([\w.]+)|^from\s+([\w.]+)\s+import', content, re.MULTILINE)
            seen = set()
            for imp in imports:
                module = imp[0] or imp[1]
                if module and module not in seen:
                    deps.append(f"- `{module}`")
                    seen.add(module)

        elif filepath.suffix in ['.js', '.ts', '.jsx', '.tsx']:
            imports = re.findall(r'from\s+[\'"]([^\'"]+)[\'"]|require\([\'"]([^\'"]+)[\'"]\)', content)
            seen = set()
            for imp in imports:
                module = imp[0] or imp[1]
                if module and module not in seen:
                    deps.append(f"- `{module}`")
                    seen.add(module)

        if not deps:
            return "*No external dependencies detected.*"

        return '\n'.join(deps[:50])  # Limit to 50

    def analyze_security_performance(self, filepath, content):
        """Analyze security and performance considerations"""
        notes = []

        # Security checks
        if 'password' in content.lower() and ('=' in content or ':' in content):
            notes.append("⚠️ **Security:** File may contain password references. Ensure no hardcoded credentials.")

        if 'api_key' in content.lower() or 'apikey' in content.lower():
            notes.append("⚠️ **Security:** File contains API key references. Verify keys are not hardcoded.")

        if 'eval(' in content or 'exec(' in content:
            notes.append("⚠️ **Security:** File uses `eval()` or `exec()`. Review for code injection risks.")

        if re.search(r'\.execute\(.*%.*\)', content):
            notes.append("⚠️ **Security:** Potential SQL injection risk detected. Use parameterized queries.")

        # Performance notes
        if len(content.splitlines()) > 1000:
            notes.append("📊 **Performance:** Large file (>1000 lines). Consider refactoring into modules.")

        if content.count('for ') > 20:
            notes.append("📊 **Performance:** Many loops detected. Profile for optimization opportunities.")

        if not notes:
            return "*No significant security or performance concerns detected.*"

        return '\n'.join(notes)

    def find_related_files(self, filepath, content):
        """Find files related to this one"""
        related = []

        # Look for local imports
        if filepath.suffix == '.py':
            local_imports = re.findall(r'from\s+\.\s*import|from\s+\.(\w+)', content)
            # These would be in the same package

        # Look for files in same directory
        parent_dir = filepath.parent
        related.append(f"**Same directory:** `{parent_dir}/` - [View folder docs](../{parent_dir}/index.md)\n")

        # Look for test files
        test_name = filepath.stem + '_test' + filepath.suffix
        related.append(f"**Potential test file:** `{test_name}`\n")

        return '\n'.join(related)

    def generate_file_keywords(self, filepath, content):
        """Generate keyword documentation for a file"""
        keywords = self.extract_keywords(content, filepath)

        kw_parts = []
        kw_parts.append(f"# {filepath.name} - Keywords\n\n")
        kw_parts.append(f"**File:** `{filepath}`\n\n")
        kw_parts.append(f"**Total Keywords:** {len(keywords)}\n\n")

        # Group keywords alphabetically
        grouped = defaultdict(list)
        for kw in keywords:
            first_char = kw[0].upper()
            grouped[first_char].append(kw)

        for letter in sorted(grouped.keys()):
            kw_parts.append(f"\n## {letter}\n\n")
            for kw in sorted(grouped[letter])[:50]:  # Limit per letter
                # Try to find where keyword is defined
                pattern = rf'\b{re.escape(kw)}\b'
                matches = list(re.finditer(pattern, content, re.IGNORECASE))

                kw_parts.append(f"### `{kw}`\n")
                kw_parts.append(f"- **Occurrences:** {len(matches)}\n")

                # Try to get context
                if matches:
                    first_match = matches[0]
                    line_start = content.rfind('\n', 0, first_match.start()) + 1
                    line_end = content.find('\n', first_match.end())
                    if line_end == -1:
                        line_end = len(content)
                    context = content[line_start:line_end].strip()
                    if len(context) > 100:
                        context = context[:100] + '...'
                    kw_parts.append(f"- **Context:** `{context}`\n")

                kw_parts.append(f"- **See:** [{filepath.name} docs](./{filepath.stem}_docs.md)\n\n")

        return ''.join(kw_parts)

    def process_text_file(self, filepath):
        """Process a single text file and generate documentation"""
        self.log_progress(f"Processing: {filepath}")

        content = self.safe_read_file(filepath)
        if content is None:
            return False

        # Create directory structure
        doc_dir = self.docs_dir / filepath.parent
        doc_dir.mkdir(parents=True, exist_ok=True)

        # Generate documentation
        docs_content = self.generate_file_docs(filepath, content)
        docs_file = doc_dir / f"{filepath.stem}_docs.md"

        with open(docs_file, 'w', encoding='utf-8') as f:
            f.write(docs_content)

        self.stats['bytes_written'] += len(docs_content)
        self.stats['words_estimated'] += self.estimate_word_count(docs_content)
        self.stats['docs_created'] += 1

        # Generate keywords
        kw_content = self.generate_file_keywords(filepath, content)
        kw_file = doc_dir / f"{filepath.stem}_kw.md"

        with open(kw_file, 'w', encoding='utf-8') as f:
            f.write(kw_content)

        self.stats['bytes_written'] += len(kw_content)
        self.stats['docs_created'] += 1

        return True

    def process_binary_file(self, filepath):
        """Generate metadata doc for binary files"""
        file_info = self.get_file_info(filepath)

        doc_dir = self.docs_dir / filepath.parent
        doc_dir.mkdir(parents=True, exist_ok=True)

        doc_content = f"""# {filepath.name} (Binary File)

**File Path:** `{filepath}`
**Size:** {file_info['size']} bytes
**Type:** Binary file ({filepath.suffix})
**Last Modified:** {file_info['modified']}

## Description

This is a binary file and cannot be processed as text.

**Handling:** This file should be handled as binary data.
"""

        docs_file = doc_dir / f"{filepath.stem}_docs.md"
        with open(docs_file, 'w', encoding='utf-8') as f:
            f.write(doc_content)

        self.stats['docs_created'] += 1
        self.stats['bytes_written'] += len(doc_content)

    def generate_folder_index(self, folder_path):
        """Generate index.md for a folder"""
        if folder_path == Path('.'):
            actual_dir = self.repo_root
            doc_folder = self.docs_dir
        else:
            actual_dir = self.repo_root / folder_path
            doc_folder = self.docs_dir / folder_path

        # Get immediate children
        try:
            children = list(actual_dir.iterdir())
        except:
            children = []

        files = [f for f in children if f.is_file() and not f.name.startswith('.')]
        subdirs = [d for d in children if d.is_dir() and not d.name.startswith('.') and d.name != 'docs']

        index_parts = []
        index_parts.append(f"# {folder_path if folder_path != Path('.') else 'Root'} - Index\n\n")
        index_parts.append(f"**Path:** `{folder_path}`\n\n")

        if subdirs:
            index_parts.append("## Subdirectories\n\n")
            for subdir in sorted(subdirs, key=lambda x: x.name):
                rel_path = subdir.relative_to(self.repo_root)
                index_parts.append(f"- [{subdir.name}/](./{subdir.name}/index.md)\n")

        if files:
            index_parts.append("\n## Files\n\n")
            for file in sorted(files, key=lambda x: x.name):
                rel_path = file.relative_to(self.repo_root)
                if rel_path in self.text_files:
                    index_parts.append(f"- [{file.name}](./{file.stem}_docs.md) - [keywords](./{file.stem}_kw.md)\n")
                elif rel_path in self.binary_files:
                    index_parts.append(f"- [{file.name}](./{file.stem}_docs.md) (binary)\n")

        doc_folder.mkdir(parents=True, exist_ok=True)
        with open(doc_folder / "index.md", 'w', encoding='utf-8') as f:
            f.write(''.join(index_parts))

        self.stats['docs_created'] += 1
        return ''.join(index_parts)

    def generate_folder_doc(self, folder_path):
        """Generate doc.md narrative for a folder"""
        if folder_path == Path('.'):
            doc_folder = self.docs_dir
            folder_name = "Root Directory"
        else:
            doc_folder = self.docs_dir / folder_path
            folder_name = folder_path.name

        doc_parts = []
        doc_parts.append(f"# {folder_name} - Documentation\n\n")
        doc_parts.append(f"**Path:** `{folder_path}`\n\n")

        # Analyze folder purpose based on name and contents
        doc_parts.append("## Purpose\n\n")

        # Common folder patterns
        folder_str = str(folder_path).lower()
        if 'test' in folder_str:
            doc_parts.append("This folder contains test files and testing utilities.\n\n")
        elif 'doc' in folder_str:
            doc_parts.append("This folder contains documentation files.\n\n")
        elif 'src' in folder_str or 'source' in folder_str:
            doc_parts.append("This folder contains source code files.\n\n")
        elif 'config' in folder_str:
            doc_parts.append("This folder contains configuration files.\n\n")
        elif 'agent' in folder_str:
            doc_parts.append("This folder contains AI agent implementations.\n\n")
        else:
            doc_parts.append(f"This folder is part of the {folder_path} module.\n\n")

        doc_parts.append("## Overview\n\n")
        doc_parts.append(f"See [index.md](./index.md) for a complete list of files in this folder.\n\n")

        doc_folder.mkdir(parents=True, exist_ok=True)
        with open(doc_folder / "doc.md", 'w', encoding='utf-8') as f:
            f.write(''.join(doc_parts))

        self.stats['docs_created'] += 1

    def run(self):
        """Run the complete documentation generation process"""
        self.log_progress("=" * 60)
        self.log_progress("Starting Repo Book Generator")
        self.log_progress("=" * 60)

        # Ensure directories exist
        self.internal_dir.mkdir(parents=True, exist_ok=True)

        # Step 1: Bootstrap
        self.log_progress("\n[1/7] Bootstrap Phase")
        repo_source = self.get_repo_source()

        # Step 2: Scan
        self.log_progress("\n[2/7] Scanning Repository")
        self.scan_repository()

        # Step 3: Create initial manifest
        self.log_progress("\n[3/7] Creating Initial Manifest")
        manifest = {
            "generator_version": "1.0.0",
            "repo_source": repo_source,
            "repo_fingerprint": self.get_repo_fingerprint(),
            "generated_at": datetime.now().isoformat(),
            "file_count": self.stats['files_scanned'],
            "text_files": len(self.text_files),
            "binary_files": len(self.binary_files),
            "folders": len(self.folders)
        }

        with open(self.docs_dir / "manifest.json", 'w') as f:
            json.dump(manifest, f, indent=2)

        # Step 4: Process text files
        self.log_progress(f"\n[4/7] Processing Text Files ({len(self.text_files)} files)")
        for i, filepath in enumerate(self.text_files, 1):
            if i % 50 == 0:
                self.log_progress(f"  Progress: {i}/{len(self.text_files)}")
                self.save_checkpoint(filepath)

            self.process_text_file(filepath)

        # Process binary files
        self.log_progress(f"\nProcessing Binary Files ({len(self.binary_files)} files)")
        for filepath in self.binary_files[:100]:  # Limit binary processing
            self.process_binary_file(filepath)

        # Step 5: Process folders
        self.log_progress(f"\n[5/7] Processing Folders ({len(self.folders)} folders)")
        all_folders = sorted(self.folders)
        all_folders.insert(0, Path('.'))  # Add root

        for folder in all_folders:
            self.generate_folder_index(folder)
            self.generate_folder_doc(folder)

        self.log_progress("\n[6/7] Generating Global Files")
        # These will be completed in next phase

        self.log_progress("\n[7/7] Finalizing")

        # Save final checkpoint
        self.save_checkpoint()

        self.log_progress("\n" + "=" * 60)
        self.log_progress("Generation Complete (Phase 1)")
        self.log_progress("=" * 60)

        return manifest

if __name__ == "__main__":
    import sys
    repo_path = sys.argv[1] if len(sys.argv) > 1 else "."
    generator = RepoBookGenerator(repo_path)
    manifest = generator.run()

    print("\n" + json.dumps({
        "repo_source": manifest['repo_source'],
        "repo_fingerprint": manifest['repo_fingerprint'],
        "files_scanned": generator.stats['files_scanned'],
        "docs_created": generator.stats['docs_created'],
        "words_estimated": generator.stats['words_estimated'],
        "bytes_written": generator.stats['bytes_written'],
        "errors": generator.stats['errors']
    }, indent=2))
