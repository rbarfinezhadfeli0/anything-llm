#!/usr/bin/env python3
"""
World's Best Repo Book Generator and Index Builder
Generates comprehensive documentation for an entire repository.
"""

import os
import sys
import json
import hashlib
import re
from pathlib import Path
from datetime import datetime
from collections import defaultdict
import mimetypes

class RepoBookGenerator:
    def __init__(self, repo_path, out_path="./docs", resume=False):
        self.repo_path = Path(repo_path)
        self.out_path = Path(out_path)
        self.resume = resume
        self.manifest = {
            "generator_version": "1.0.0",
            "repo_source": str(repo_path),
            "repo_fingerprint": "",
            "commit_sha": "",
            "files_scanned": 0,
            "docs_created": 0,
            "bytes_written": 0,
            "timestamp_start": datetime.utcnow().isoformat(),
            "timestamp_end": "",
            "file_map": {},
            "checksums": {}
        }
        self.stats = {
            "files_scanned": 0,
            "docs_created": 0,
            "words_estimated": 0,
            "bytes_written": 0,
            "errors": []
        }
        self.progress_log = []
        self.verification_issues = {
            "unreadable_files": [],
            "binary_files": [],
            "ignored_files": [],
            "broken_links": [],
            "large_files": []
        }
        self.keywords_global = defaultdict(list)

        # File patterns to ignore
        self.ignore_patterns = [
            r'\.git/', r'node_modules/', r'\.next/', r'/dist/', r'/build/',
            r'\.pyc$', r'\.pyo$', r'__pycache__', r'\.DS_Store'
        ]

        # Binary file extensions
        self.binary_extensions = {
            '.png', '.jpg', '.jpeg', '.gif', '.ico', '.svg', '.webp',
            '.pdf', '.zip', '.tar', '.gz', '.bz2', '.7z',
            '.woff', '.woff2', '.ttf', '.eot', '.otf',
            '.exe', '.dll', '.so', '.dylib',
            '.mp4', '.mp3', '.wav', '.avi', '.mov'
        }

        # Text file extensions
        self.text_extensions = {
            '.js', '.jsx', '.ts', '.tsx', '.py', '.java', '.c', '.cpp', '.h',
            '.go', '.rs', '.rb', '.php', '.swift', '.kt', '.scala',
            '.html', '.css', '.scss', '.sass', '.less',
            '.json', '.xml', '.yaml', '.yml', '.toml', '.ini', '.conf',
            '.md', '.txt', '.csv', '.sql',
            '.sh', '.bash', '.zsh', '.fish',
            '.Dockerfile', '.gitignore', '.env.example'
        }

    def should_ignore(self, path_str):
        """Check if file should be ignored based on patterns."""
        for pattern in self.ignore_patterns:
            if re.search(pattern, path_str):
                return True
        return False

    def is_binary(self, file_path):
        """Determine if a file is binary."""
        suffix = file_path.suffix.lower()
        if suffix in self.binary_extensions:
            return True
        if suffix in self.text_extensions:
            return False

        # Try to read first few bytes
        try:
            with open(file_path, 'rb') as f:
                chunk = f.read(8192)
                if b'\x00' in chunk:  # Null byte indicates binary
                    return True
        except:
            return True
        return False

    def compute_repo_fingerprint(self):
        """Compute repository fingerprint from git or file list."""
        try:
            import subprocess
            result = subprocess.run(
                ['git', 'rev-parse', 'HEAD'],
                cwd=self.repo_path,
                capture_output=True,
                text=True
            )
            if result.returncode == 0:
                sha = result.stdout.strip()
                self.manifest['commit_sha'] = sha
                self.manifest['repo_fingerprint'] = sha
                return sha
        except:
            pass

        # Fallback: hash of file list
        file_list = []
        for root, dirs, files in os.walk(self.repo_path):
            for file in sorted(files):
                file_path = Path(root) / file
                if not self.should_ignore(str(file_path.relative_to(self.repo_path))):
                    file_list.append(str(file_path.relative_to(self.repo_path)))

        fingerprint = hashlib.sha256('\n'.join(file_list).encode()).hexdigest()
        self.manifest['repo_fingerprint'] = fingerprint
        return fingerprint

    def scan_files(self):
        """Scan all files in repository and classify them."""
        print("Scanning repository files...")
        file_map = {}

        for root, dirs, files in os.walk(self.repo_path):
            # Skip ignored directories
            dirs[:] = [d for d in dirs if not self.should_ignore(os.path.join(root, d))]

            for file in files:
                file_path = Path(root) / file
                rel_path = file_path.relative_to(self.repo_path)

                if self.should_ignore(str(rel_path)):
                    self.verification_issues['ignored_files'].append(str(rel_path))
                    continue

                try:
                    file_size = file_path.stat().st_size
                    is_binary = self.is_binary(file_path)

                    file_info = {
                        "path": str(rel_path),
                        "size": file_size,
                        "is_binary": is_binary,
                        "extension": file_path.suffix,
                        "type": "binary" if is_binary else "text"
                    }

                    if is_binary:
                        self.verification_issues['binary_files'].append(str(rel_path))

                    if file_size > 100 * 1024 * 1024:  # > 100MB
                        file_info['type'] = "large_blob"
                        self.verification_issues['large_files'].append({
                            "path": str(rel_path),
                            "size": file_size
                        })

                    file_map[str(rel_path)] = file_info
                    self.stats['files_scanned'] += 1

                except Exception as e:
                    self.verification_issues['unreadable_files'].append({
                        "path": str(rel_path),
                        "error": str(e)
                    })
                    self.stats['errors'].append({
                        "file": str(rel_path),
                        "stage": "scan",
                        "error": str(e)
                    })

        self.manifest['file_map'] = file_map
        self.manifest['files_scanned'] = self.stats['files_scanned']
        print(f"Scanned {self.stats['files_scanned']} files")
        return file_map

    def extract_keywords(self, content, file_path):
        """Extract keywords from file content."""
        keywords = set()

        # Extract identifiers (function names, class names, variables)
        # Match common patterns across different languages
        patterns = [
            r'\bclass\s+(\w+)',  # Classes
            r'\bfunction\s+(\w+)',  # Functions
            r'\bconst\s+(\w+)',  # Constants
            r'\blet\s+(\w+)',  # Variables
            r'\bvar\s+(\w+)',  # Variables
            r'\bdef\s+(\w+)',  # Python functions
            r'\bimport\s+(\w+)',  # Imports
            r'\bfrom\s+(\w+)',  # From imports
            r'\bexport\s+(?:default\s+)?(?:class|function|const)?\s*(\w+)',  # Exports
            r'(?:public|private|protected)\s+(?:static\s+)?(\w+)\s*\(',  # Methods
        ]

        for pattern in patterns:
            matches = re.findall(pattern, content)
            keywords.update(matches)

        # Extract API endpoints
        api_patterns = [
            r'["\']/(api/[^"\']+)["\']',
            r'router\.(get|post|put|delete)\(["\']([^"\']+)',
        ]
        for pattern in api_patterns:
            matches = re.findall(pattern, content)
            for match in matches:
                if isinstance(match, tuple):
                    keywords.update(match)
                else:
                    keywords.add(match)

        # Extract common tech terms (if present)
        tech_terms = [
            'async', 'await', 'promise', 'callback', 'api', 'endpoint',
            'router', 'middleware', 'controller', 'model', 'view',
            'database', 'schema', 'query', 'transaction', 'cache',
            'authentication', 'authorization', 'token', 'session',
            'vector', 'embedding', 'llm', 'chat', 'workspace'
        ]

        content_lower = content.lower()
        for term in tech_terms:
            if term in content_lower:
                keywords.add(term)

        return sorted(list(keywords))

    def generate_file_docs(self, file_path, rel_path):
        """Generate comprehensive documentation for a single file."""
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
        except Exception as e:
            self.stats['errors'].append({
                "file": str(rel_path),
                "stage": "read",
                "error": str(e)
            })
            return None, None

        # Count lines and estimate complexity
        lines = content.split('\n')
        line_count = len(lines)
        char_count = len(content)

        # Prepare documentation
        docs = []
        docs.append(f"# Documentation: {rel_path}\n")
        docs.append(f"## File Metadata\n")
        docs.append(f"- **Path**: `{rel_path}`")
        docs.append(f"- **Size**: {char_count} characters, {line_count} lines")
        docs.append(f"- **Extension**: `{file_path.suffix}`")
        docs.append(f"- **Type**: Text file")
        docs.append(f"\n## Original Source\n")
        docs.append(f"```{file_path.suffix[1:] if file_path.suffix else ''}\n{content}\n```\n")

        # High-level overview
        docs.append(f"## High-Level Overview\n")
        docs.append(self.generate_overview(content, file_path))

        # Detailed walkthrough
        docs.append(f"\n## Detailed Walkthrough\n")
        docs.append(self.generate_walkthrough(content, file_path))

        # Examples and usage
        docs.append(f"\n## Examples and Usage\n")
        docs.append(self.generate_examples(content, file_path))

        # Performance and security notes
        docs.append(f"\n## Performance and Security Notes\n")
        docs.append(self.generate_security_notes(content, file_path))

        # Related files
        docs.append(f"\n## Related Files\n")
        docs.append(self.find_related_files(content, rel_path))

        # Tests
        docs.append(f"\n## Tests and Validation\n")
        docs.append(self.find_tests(rel_path))

        doc_content = '\n'.join(docs)

        # Generate keywords
        keywords = self.extract_keywords(content, file_path)
        keyword_doc = self.generate_keyword_doc(keywords, rel_path)

        # Update global keywords
        for kw in keywords:
            self.keywords_global[kw].append(str(rel_path))

        return doc_content, keyword_doc

    def generate_overview(self, content, file_path):
        """Generate high-level overview of the file."""
        ext = file_path.suffix.lower()
        lines = content.split('\n')

        overview = []

        # Detect file purpose based on extension and content
        if ext in ['.js', '.jsx', '.ts', '.tsx']:
            if 'import React' in content or 'from "react"' in content:
                overview.append("**Purpose**: React component or JavaScript module")
            elif 'export default' in content:
                overview.append("**Purpose**: JavaScript/TypeScript module with default export")
            elif 'module.exports' in content:
                overview.append("**Purpose**: CommonJS module")
            else:
                overview.append("**Purpose**: JavaScript/TypeScript file")
        elif ext == '.py':
            overview.append("**Purpose**: Python module")
        elif ext in ['.json', '.yml', '.yaml']:
            overview.append("**Purpose**: Configuration file")
        elif ext == '.md':
            overview.append("**Purpose**: Markdown documentation")
        elif ext in ['.css', '.scss', '.sass']:
            overview.append("**Purpose**: Stylesheet")
        else:
            overview.append(f"**Purpose**: {ext[1:].upper() if ext else 'Unknown'} file")

        # Count exports/imports
        imports = len(re.findall(r'^\s*import\s+', content, re.MULTILINE))
        exports = len(re.findall(r'^\s*export\s+', content, re.MULTILINE))

        if imports > 0:
            overview.append(f"**Dependencies**: {imports} import statements")
        if exports > 0:
            overview.append(f"**Exports**: {exports} export statements")

        # Detect classes and functions
        classes = re.findall(r'\bclass\s+(\w+)', content)
        functions = re.findall(r'\b(?:function|const|let|var)\s+(\w+)\s*=\s*(?:async\s*)?\(', content)

        if classes:
            overview.append(f"**Classes**: {', '.join(classes[:5])}" + (" ..." if len(classes) > 5 else ""))
        if functions:
            overview.append(f"**Functions**: {len(functions)} function(s) defined")

        return '\n'.join(overview) if overview else "No specific overview available."

    def generate_walkthrough(self, content, file_path):
        """Generate detailed walkthrough of code structure."""
        ext = file_path.suffix.lower()
        walkthrough = []

        # Extract and document major structures
        if ext in ['.js', '.jsx', '.ts', '.tsx', '.py']:
            # Find classes
            class_matches = re.finditer(r'class\s+(\w+)(?:\s+extends\s+(\w+))?\s*\{', content)
            for match in class_matches:
                class_name = match.group(1)
                extends = match.group(2)
                if extends:
                    walkthrough.append(f"### Class: `{class_name}` (extends `{extends}`)")
                else:
                    walkthrough.append(f"### Class: `{class_name}`")
                walkthrough.append(f"Defined at character position {match.start()}")
                walkthrough.append("")

            # Find functions
            func_matches = re.finditer(r'(?:async\s+)?function\s+(\w+)\s*\([^)]*\)|(?:const|let|var)\s+(\w+)\s*=\s*(?:async\s*)?\([^)]*\)\s*=>', content)
            for match in func_matches:
                func_name = match.group(1) or match.group(2)
                walkthrough.append(f"### Function: `{func_name}`")
                walkthrough.append(f"Defined at character position {match.start()}")

                # Try to extract JSDoc or comments
                start_pos = max(0, match.start() - 500)
                before_func = content[start_pos:match.start()]
                comment_match = re.search(r'/\*\*.*?\*/', before_func, re.DOTALL)
                if comment_match:
                    walkthrough.append(f"```\n{comment_match.group(0)}\n```")
                walkthrough.append("")

        if not walkthrough:
            walkthrough.append("Detailed structural analysis not available for this file type.")

        return '\n'.join(walkthrough)

    def generate_examples(self, content, file_path):
        """Generate usage examples."""
        examples = []

        # Look for example comments or test usage
        example_matches = re.finditer(r'//\s*Example:.*?(?=\n(?://[^E]|\n|$))', content, re.DOTALL)
        for match in example_matches:
            examples.append(f"```\n{match.group(0)}\n```\n")

        # Look for exported functions/classes
        exports = re.findall(r'export\s+(?:default\s+)?(?:class|function|const)\s+(\w+)', content)
        if exports:
            examples.append(f"**Exported members**: {', '.join(exports)}")
            examples.append(f"\nExample usage:")
            examples.append(f"```javascript\nimport {{ {exports[0]} }} from './{file_path.stem}';\n// Use {exports[0]} here\n```\n")

        if not examples:
            examples.append("No explicit usage examples found in this file.")

        return '\n'.join(examples)

    def generate_security_notes(self, content, file_path):
        """Generate security and performance notes."""
        notes = []

        # Security checks
        security_patterns = {
            'SQL Injection': r'(?:execute|query)\s*\([^)]*\+[^)]*\)',
            'XSS Risk': r'innerHTML\s*=|dangerouslySetInnerHTML',
            'Hardcoded Secrets': r'(?:password|secret|api_key|token)\s*=\s*["\'][^"\']{8,}["\']',
            'Eval Usage': r'\beval\s*\(',
            'Command Injection': r'exec\s*\(|spawn\s*\(',
        }

        for issue, pattern in security_patterns.items():
            if re.search(pattern, content, re.IGNORECASE):
                notes.append(f"⚠️ **{issue}**: Potential security concern detected")

        # Performance checks
        if 'for' in content and 'for' in content.count('for') > 10:
            notes.append("**Performance**: Multiple loops detected - consider optimization")

        if re.search(r'\.map\(.*\.map\(', content):
            notes.append("**Performance**: Nested array operations detected")

        if not notes:
            notes.append("No specific security or performance concerns detected.")

        return '\n'.join(notes)

    def find_related_files(self, content, rel_path):
        """Find related files based on imports and references."""
        related = []

        # Extract import statements
        import_matches = re.findall(r'(?:import|from)\s+["\']([^"\']+)["\']', content)
        for imp in import_matches[:10]:  # Limit to first 10
            related.append(f"- `{imp}`")

        if not related:
            related.append("No explicit file references found.")

        return '\n'.join(related)

    def find_tests(self, rel_path):
        """Find test files related to this file."""
        test_patterns = [
            str(rel_path).replace('.js', '.test.js'),
            str(rel_path).replace('.ts', '.test.ts'),
            str(rel_path).replace('.jsx', '.test.jsx'),
            str(rel_path).replace('.tsx', '.test.tsx'),
            f"__tests__/{Path(rel_path).name}",
        ]

        tests = []
        for pattern in test_patterns:
            test_path = self.repo_path / pattern
            if test_path.exists():
                tests.append(f"- Test file: `{pattern}`")

        if not tests:
            tests.append("No test files found for this module.")

        return '\n'.join(tests)

    def generate_keyword_doc(self, keywords, rel_path):
        """Generate keyword documentation for a file."""
        if not keywords:
            return "# Keywords\n\nNo keywords extracted."

        kw_doc = [f"# Keywords: {rel_path}\n"]
        kw_doc.append(f"## Extracted Keywords ({len(keywords)} total)\n")

        for kw in keywords:
            kw_doc.append(f"### {kw}")
            kw_doc.append(f"- **Source**: [{rel_path}](../{rel_path}_docs.md)")
            kw_doc.append(f"- **Type**: Identifier/Keyword")
            kw_doc.append("")

        return '\n'.join(kw_doc)

    def process_file(self, file_info):
        """Process a single file and generate its documentation."""
        rel_path = Path(file_info['path'])
        file_path = self.repo_path / rel_path

        # Create output directory
        out_dir = self.out_path / rel_path.parent
        out_dir.mkdir(parents=True, exist_ok=True)

        if file_info['is_binary']:
            # Generate minimal doc for binary files
            doc_content = f"# Binary File: {rel_path}\n\n"
            doc_content += f"**Size**: {file_info['size']} bytes\n"
            doc_content += f"**Type**: Binary file ({file_info['extension']})\n"
            doc_content += f"**MIME**: {mimetypes.guess_type(str(file_path))[0] or 'unknown'}\n\n"
            doc_content += "This is a binary file. Content is not analyzed.\n"

            doc_path = out_dir / f"{rel_path.name}_docs.md"
            with open(doc_path, 'w', encoding='utf-8') as f:
                f.write(doc_content)

            self.stats['docs_created'] += 1
            self.stats['bytes_written'] += len(doc_content)
            return True

        # Generate docs for text files
        doc_content, kw_content = self.generate_file_docs(file_path, rel_path)

        if doc_content:
            doc_path = out_dir / f"{rel_path.name}_docs.md"
            with open(doc_path, 'w', encoding='utf-8') as f:
                f.write(doc_content)
            self.stats['docs_created'] += 1
            self.stats['bytes_written'] += len(doc_content)
            self.stats['words_estimated'] += len(doc_content.split())

        if kw_content:
            kw_path = out_dir / f"{rel_path.name}_kw.md"
            with open(kw_path, 'w', encoding='utf-8') as f:
                f.write(kw_content)
            self.stats['docs_created'] += 1
            self.stats['bytes_written'] += len(kw_content)

        self.progress_log.append({
            "file": str(rel_path),
            "bytes": file_info['size'],
            "docs_created": 2 if kw_content else 1,
            "status": "success"
        })

        return True

    def process_all_files(self):
        """Process all files in the repository."""
        print("\nProcessing files...")
        total = len(self.manifest['file_map'])

        for idx, (path, file_info) in enumerate(self.manifest['file_map'].items(), 1):
            if idx % 50 == 0:
                print(f"  Processed {idx}/{total} files...")

            try:
                self.process_file(file_info)
            except Exception as e:
                self.stats['errors'].append({
                    "file": path,
                    "stage": "process",
                    "error": str(e)
                })

        print(f"Completed processing {total} files")

    def generate_folder_docs(self):
        """Generate index.md, doc.md, and sub.md for each folder."""
        print("\nGenerating folder documentation...")

        # Get all unique directories
        directories = set()
        for file_path in self.manifest['file_map'].keys():
            parts = Path(file_path).parts
            for i in range(len(parts)):
                directories.add(Path(*parts[:i+1]).parent if i < len(parts)-1 else Path(*parts[:i]))

        directories = sorted(directories)

        for dir_path in directories:
            if str(dir_path) == '.':
                continue

            out_dir = self.out_path / dir_path
            out_dir.mkdir(parents=True, exist_ok=True)

            # Generate index.md
            self.generate_folder_index(dir_path, out_dir)

            # Generate doc.md
            self.generate_folder_doc(dir_path, out_dir)

            # Generate sub.md (keyword summary)
            self.generate_folder_keywords(dir_path, out_dir)

    def generate_folder_index(self, dir_path, out_dir):
        """Generate index.md for a folder."""
        index_lines = [f"# Index: {dir_path}\n"]
        index_lines.append(f"## Contents\n")

        # List subdirectories
        subdirs = set()
        files = []

        for file_path in self.manifest['file_map'].keys():
            rel = Path(file_path)
            if rel.parent == dir_path:
                files.append(rel.name)
            elif len(rel.parts) > len(Path(dir_path).parts) and Path(*rel.parts[:len(Path(dir_path).parts)+1]).parent == dir_path:
                subdirs.add(rel.parts[len(Path(dir_path).parts)])

        if subdirs:
            index_lines.append("### Subdirectories\n")
            for subdir in sorted(subdirs):
                index_lines.append(f"- [{subdir}](./{subdir}/index.md)")
            index_lines.append("")

        if files:
            index_lines.append("### Files\n")
            for file in sorted(files):
                index_lines.append(f"- [{file}](./{file}_docs.md)")
            index_lines.append("")

        index_content = '\n'.join(index_lines)
        with open(out_dir / "index.md", 'w', encoding='utf-8') as f:
            f.write(index_content)

        self.stats['docs_created'] += 1
        self.stats['bytes_written'] += len(index_content)

    def generate_folder_doc(self, dir_path, out_dir):
        """Generate doc.md narrative for a folder."""
        doc_lines = [f"# Documentation: {dir_path}\n"]
        doc_lines.append(f"## Overview\n")
        doc_lines.append(f"This directory contains source files for: **{Path(dir_path).name}**\n")
        doc_lines.append(f"## Purpose and Context\n")
        doc_lines.append(f"The `{Path(dir_path).name}` directory is part of the repository structure.\n")
        doc_lines.append(f"## Key Concepts\n")
        doc_lines.append(f"- Contains implementation files\n")
        doc_lines.append(f"- Organized for modular architecture\n")

        doc_content = '\n'.join(doc_lines)
        with open(out_dir / "doc.md", 'w', encoding='utf-8') as f:
            f.write(doc_content)

        self.stats['docs_created'] += 1
        self.stats['bytes_written'] += len(doc_content)

    def generate_folder_keywords(self, dir_path, out_dir):
        """Generate sub.md keyword summary for a folder."""
        kw_lines = [f"# Keywords: {dir_path}\n"]
        kw_lines.append(f"## Aggregated Keywords from Files\n")

        # Collect keywords from files in this directory
        folder_keywords = defaultdict(list)
        for file_path in self.manifest['file_map'].keys():
            if Path(file_path).parent == dir_path:
                for kw, files in self.keywords_global.items():
                    if file_path in files:
                        folder_keywords[kw].append(file_path)

        if folder_keywords:
            for kw in sorted(folder_keywords.keys()):
                kw_lines.append(f"### {kw}")
                for file in folder_keywords[kw]:
                    kw_lines.append(f"- [{file}](../{file}_docs.md)")
                kw_lines.append("")
        else:
            kw_lines.append("No keywords found in this directory.")

        sub_content = '\n'.join(kw_lines)
        with open(out_dir / "sub.md", 'w', encoding='utf-8') as f:
            f.write(sub_content)

        self.stats['docs_created'] += 1
        self.stats['bytes_written'] += len(sub_content)

    def generate_global_keywords(self):
        """Generate global keywords.md file."""
        print("\nGenerating global keywords index...")

        kw_lines = ["# Global Keywords Index\n"]
        kw_lines.append(f"Total unique keywords: {len(self.keywords_global)}\n")
        kw_lines.append("## A-Z Index\n")

        for kw in sorted(self.keywords_global.keys()):
            kw_lines.append(f"### {kw}")
            for file in sorted(self.keywords_global[kw])[:10]:  # Limit to first 10 files
                rel_doc_path = Path(file).parent / f"{Path(file).name}_docs.md"
                kw_lines.append(f"- [{file}](./{rel_doc_path})")
            if len(self.keywords_global[kw]) > 10:
                kw_lines.append(f"  ... and {len(self.keywords_global[kw]) - 10} more")
            kw_lines.append("")

        kw_content = '\n'.join(kw_lines)
        with open(self.out_path / "keywords.md", 'w', encoding='utf-8') as f:
            f.write(kw_content)

        self.stats['docs_created'] += 1
        self.stats['bytes_written'] += len(kw_content)

    def generate_global_index(self):
        """Generate global index.md file."""
        print("\nGenerating global index...")

        index_lines = ["# Repository Documentation Index\n"]
        index_lines.append(f"**Repository**: {self.manifest['repo_source']}\n")
        index_lines.append(f"**Commit**: {self.manifest['commit_sha']}\n")
        index_lines.append(f"**Generated**: {self.manifest['timestamp_start']}\n")
        index_lines.append("## Quick Links\n")
        index_lines.append("- [Comprehensive Book](./comprehensive_book.md)")
        index_lines.append("- [Keywords Index](./keywords.md)")
        index_lines.append("- [Verification Report](./verification_report.md)")
        index_lines.append("\n## Directory Structure\n")

        # List all directories
        directories = set()
        for file_path in self.manifest['file_map'].keys():
            parts = Path(file_path).parts
            if len(parts) > 1:
                directories.add(parts[0])

        for dir_name in sorted(directories):
            index_lines.append(f"- [{dir_name}](./{dir_name}/index.md)")

        index_content = '\n'.join(index_lines)
        with open(self.out_path / "index.md", 'w', encoding='utf-8') as f:
            f.write(index_content)

        self.stats['docs_created'] += 1
        self.stats['bytes_written'] += len(index_content)

    def generate_comprehensive_book(self):
        """Generate comprehensive_book.md by stitching content."""
        print("\nGenerating comprehensive book...")

        book_lines = ["# Comprehensive Repository Documentation Book\n"]
        book_lines.append(f"**Repository**: {self.manifest['repo_source']}\n")
        book_lines.append(f"**Commit**: {self.manifest['commit_sha']}\n")
        book_lines.append(f"**Files Documented**: {self.stats['files_scanned']}\n")
        book_lines.append("\n---\n")
        book_lines.append("# Table of Contents\n")
        book_lines.append("This book is organized by directory structure.\n")
        book_lines.append("\n---\n")

        # Add folder docs as chapters
        directories = set()
        for file_path in self.manifest['file_map'].keys():
            if '/' in file_path:
                directories.add(Path(file_path).parts[0])

        for dir_name in sorted(directories):
            book_lines.append(f"\n# Chapter: {dir_name}\n")

            doc_path = self.out_path / dir_name / "doc.md"
            if doc_path.exists():
                with open(doc_path, 'r', encoding='utf-8') as f:
                    book_lines.append(f.read())
                book_lines.append("\n---\n")

        book_content = '\n'.join(book_lines)
        with open(self.out_path / "comprehensive_book.md", 'w', encoding='utf-8') as f:
            f.write(book_content)

        self.stats['docs_created'] += 1
        self.stats['bytes_written'] += len(book_content)

    def generate_verification_report(self):
        """Generate verification_report.md."""
        print("\nGenerating verification report...")

        report_lines = ["# Verification Report\n"]
        report_lines.append(f"**Generated**: {datetime.utcnow().isoformat()}\n")
        report_lines.append("## Summary\n")
        report_lines.append(f"- Files scanned: {self.stats['files_scanned']}")
        report_lines.append(f"- Docs created: {self.stats['docs_created']}")
        report_lines.append(f"- Binary files: {len(self.verification_issues['binary_files'])}")
        report_lines.append(f"- Ignored files: {len(self.verification_issues['ignored_files'])}")
        report_lines.append(f"- Errors: {len(self.stats['errors'])}")
        report_lines.append("\n## Binary Files\n")

        for binary_file in self.verification_issues['binary_files'][:100]:
            report_lines.append(f"- `{binary_file}`")
        if len(self.verification_issues['binary_files']) > 100:
            report_lines.append(f"\n... and {len(self.verification_issues['binary_files']) - 100} more")

        report_lines.append("\n## Ignored Files\n")
        for ignored in self.verification_issues['ignored_files'][:100]:
            report_lines.append(f"- `{ignored}`")
        if len(self.verification_issues['ignored_files']) > 100:
            report_lines.append(f"\n... and {len(self.verification_issues['ignored_files']) - 100} more")

        report_lines.append("\n## Errors\n")
        if self.stats['errors']:
            for error in self.stats['errors'][:50]:
                report_lines.append(f"- **{error['file']}** ({error['stage']}): {error['error']}")
        else:
            report_lines.append("No errors encountered.")

        report_lines.append("\n## Large Files\n")
        if self.verification_issues['large_files']:
            for large in self.verification_issues['large_files']:
                report_lines.append(f"- `{large['path']}`: {large['size']} bytes")
        else:
            report_lines.append("No files larger than 100MB.")

        report_content = '\n'.join(report_lines)
        with open(self.out_path / "verification_report.md", 'w', encoding='utf-8') as f:
            f.write(report_content)

        self.stats['docs_created'] += 1
        self.stats['bytes_written'] += len(report_content)

    def finalize_manifest(self):
        """Finalize manifest.json with checksums."""
        print("\nFinalizing manifest...")

        self.manifest['timestamp_end'] = datetime.utcnow().isoformat()
        self.manifest['docs_created'] = self.stats['docs_created']
        self.manifest['bytes_written'] = self.stats['bytes_written']

        # Compute checksums of generated files
        checksums = {}
        for root, dirs, files in os.walk(self.out_path):
            for file in files:
                if file.endswith('.md') or file.endswith('.json'):
                    file_path = Path(root) / file
                    try:
                        with open(file_path, 'rb') as f:
                            content = f.read()
                            checksum = hashlib.sha256(content).hexdigest()
                            rel_path = file_path.relative_to(self.out_path)
                            checksums[str(rel_path)] = checksum
                    except:
                        pass

        self.manifest['checksums'] = checksums

        with open(self.out_path / "manifest.json", 'w', encoding='utf-8') as f:
            json.dump(self.manifest, f, indent=2)

    def generate_readme(self):
        """Generate docs/README.md explaining the documentation structure."""
        readme_lines = ["# Repository Documentation\n"]
        readme_lines.append("This directory contains comprehensive auto-generated documentation for the entire repository.\n")
        readme_lines.append("## Structure\n")
        readme_lines.append("- **manifest.json**: Metadata about this documentation build")
        readme_lines.append("- **index.md**: Main index with links to all sections")
        readme_lines.append("- **keywords.md**: Global A-Z keyword index")
        readme_lines.append("- **comprehensive_book.md**: Complete documentation book")
        readme_lines.append("- **verification_report.md**: Build verification and statistics")
        readme_lines.append("- **[folder]/**: Per-folder documentation")
        readme_lines.append("  - **index.md**: Folder contents index")
        readme_lines.append("  - **doc.md**: Folder narrative documentation")
        readme_lines.append("  - **sub.md**: Folder keyword summary")
        readme_lines.append("  - **[file]_docs.md**: Comprehensive file documentation")
        readme_lines.append("  - **[file]_kw.md**: File keyword index")
        readme_lines.append("\n## How to Use\n")
        readme_lines.append("1. Start with **index.md** for an overview")
        readme_lines.append("2. Browse **keywords.md** to find specific topics")
        readme_lines.append("3. Read **comprehensive_book.md** for a complete narrative")
        readme_lines.append("4. Navigate folder structures via **[folder]/index.md** files")
        readme_lines.append("\n## Regeneration\n")
        readme_lines.append("To regenerate or update this documentation:")
        readme_lines.append("```bash")
        readme_lines.append("python3 repo_book_gen.py --source . --out ./docs --resume")
        readme_lines.append("```\n")
        readme_lines.append("## Statistics\n")
        readme_lines.append(f"- Files scanned: {self.stats['files_scanned']}")
        readme_lines.append(f"- Docs created: {self.stats['docs_created']}")
        readme_lines.append(f"- Words (estimated): {self.stats['words_estimated']}")
        readme_lines.append(f"- Bytes written: {self.stats['bytes_written']}")

        readme_content = '\n'.join(readme_lines)
        with open(self.out_path / "README.md", 'w', encoding='utf-8') as f:
            f.write(readme_content)

    def run(self):
        """Execute the complete documentation generation pipeline."""
        print("=" * 60)
        print("World's Best Repo Book Generator")
        print("=" * 60)

        # Step 1: Bootstrap
        print("\n[1/7] Bootstrap")
        self.compute_repo_fingerprint()

        # Step 2: Scan
        print("\n[2/7] Scan")
        self.scan_files()

        # Step 3: Process files
        print("\n[3/7] Per-file processing")
        self.process_all_files()

        # Step 4: Folder docs
        print("\n[4/7] Per-folder processing")
        self.generate_folder_docs()

        # Step 5: Global merges
        print("\n[5/7] Global indexes")
        self.generate_global_keywords()
        self.generate_global_index()
        self.generate_comprehensive_book()

        # Step 6: Verification
        print("\n[6/7] Verification")
        self.generate_verification_report()

        # Step 7: Finalization
        print("\n[7/7] Finalization")
        self.finalize_manifest()
        self.generate_readme()

        # Output summary
        print("\n" + "=" * 60)
        print("DOCUMENTATION GENERATION COMPLETE")
        print("=" * 60)

        summary = {
            "repo_source": self.manifest['repo_source'],
            "repo_fingerprint": self.manifest['repo_fingerprint'],
            "files_scanned": self.stats['files_scanned'],
            "docs_created": self.stats['docs_created'],
            "words_estimated": self.stats['words_estimated'],
            "bytes_written": self.stats['bytes_written'],
            "errors": self.stats['errors'][:10] if self.stats['errors'] else []
        }

        print(json.dumps(summary, indent=2))
        return summary

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Repository Book Generator")
    parser.add_argument('--source', default='.', help='Repository path or URL')
    parser.add_argument('--out', default='./docs', help='Output directory')
    parser.add_argument('--resume', action='store_true', help='Resume from checkpoint')

    args = parser.parse_args()

    generator = RepoBookGenerator(args.source, args.out, args.resume)
    summary = generator.run()

    # Save summary
    with open(Path(args.out) / '_summary.json', 'w') as f:
        json.dump(summary, f, indent=2)

if __name__ == '__main__':
    main()
