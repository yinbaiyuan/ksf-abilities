#!/usr/bin/env python3
"""Extract fenced PlantUML without changing Markdown; render local SVGs and a receipt."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import xml.etree.ElementTree as ET


def extract(text):
    diagrams = []
    fence = None
    body = []
    start = 0
    for line_no, line in enumerate(text.splitlines(), 1):
        if fence is None:
            match = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
            if match:
                marker, info = match.groups()
                fence = (marker[0], len(marker), info.strip().lower() == 'plantuml')
                start = line_no + 1
                body = []
        else:
            marker, length, selected = fence
            if re.fullmatch(r' {0,3}' + re.escape(marker) + '{' + str(length) + r',}\s*', line):
                if selected:
                    source = '\n'.join(body) + '\n'
                    if len(re.findall(r'^\s*@startuml(?:\s.*)?$', source, re.M)) != 1 or len(re.findall(r'^\s*@enduml\s*$', source, re.M)) != 1:
                        raise ValueError(f'line {start}: each plantuml fence requires exactly one @startuml/@enduml pair')
                    stripped = source.strip().splitlines()
                    if not stripped[0].strip().startswith('@startuml') or stripped[-1].strip() != '@enduml':
                        raise ValueError(f'line {start}: content outside @startuml/@enduml')
                    diagrams.append((start, source))
                fence = None
            elif selected:
                body.append(line)
    if fence is not None and fence[2]:
        raise ValueError(f'line {start}: unclosed plantuml fence')
    if not diagrams:
        raise ValueError('no plantuml fenced blocks found')
    return diagrams


def run(args):
    source_path = Path(args.markdown).resolve()
    raw = source_path.read_bytes()
    diagrams = extract(raw.decode('utf-8'))
    out = Path(args.out).resolve()
    # Each run has its own output: failed renders cannot expose stale SVGs.
    out.mkdir(parents=True, exist_ok=False)
    report = {'source': str(source_path), 'sha256': hashlib.sha256(raw).hexdigest(),
              'layout': 'as declared in source', 'format': 'svg', 'status': 'failed', 'diagrams': []}
    for i, (line, source) in enumerate(diagrams, 1):
        name = f'{i:02d}'
        (out / (name + '.puml')).write_text(source, encoding='utf-8')
        report['diagrams'].append({'index': i, 'line': line, 'source': name + '.puml',
                                  'sha256': hashlib.sha256(source.encode()).hexdigest(), 'status': 'not-rendered'})
    try:
        jar = Path(args.jar).resolve() if args.jar else None
        if jar is None or not jar.is_file():
            raise ValueError('PlantUML jar unavailable: pass --jar or set PLANTUML_JAR')
        command = [args.java, '-Djava.awt.headless=true', '-Dfile.encoding=UTF-8',
                   '-DPLANTUML_SECURITY_PROFILE=SANDBOX', '-jar', str(jar)]
        report['jar'] = str(jar)
        report['jar_sha256'] = hashlib.sha256(jar.read_bytes()).hexdigest()
        version = subprocess.run(command + ['-version'], capture_output=True, timeout=args.timeout)
        report['renderer_version'] = version.stdout.decode('utf-8', errors='replace')
        for entry, (_, source) in zip(report['diagrams'], diagrams):
            try:
                result = subprocess.run(command + ['-tsvg', '-pipe', '-failfast2'], input=source.encode('utf-8'),
                                        capture_output=True, timeout=args.timeout)
                entry['exit_code'] = result.returncode
                entry['stderr'] = result.stderr.decode('utf-8', errors='replace')
                if result.returncode:
                    raise ValueError(f'PlantUML exited {result.returncode}')
                root = ET.fromstring(result.stdout)
                if root.tag != '{http://www.w3.org/2000/svg}svg' or root.get('data-diagram-type', '').upper() == 'ERROR':
                    raise ValueError('renderer did not return a successful SVG')
                name = f"{entry['index']:02d}.svg"
                (out / name).write_bytes(result.stdout)
                entry.update(status='rendered', svg=name)
            except (OSError, ValueError, ET.ParseError, subprocess.TimeoutExpired) as exc:
                entry.update(status='failed', error=str(exc))
        if all(e['status'] == 'rendered' for e in report['diagrams']):
            report['status'] = 'rendered'
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        report['error'] = str(exc)
    (out / 'render.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report['status'] == 'rendered' else 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('markdown')
    parser.add_argument('--out', required=True, help='new directory; must not already exist')
    parser.add_argument('--jar', default=os.environ.get('PLANTUML_JAR'))
    parser.add_argument('--java', default='java')
    parser.add_argument('--timeout', type=float, default=45, help='seconds per process')
    args = parser.parse_args()
    if args.timeout <= 0:
        parser.error('--timeout must be positive')
    try:
        return run(args)
    except (OSError, UnicodeError, ValueError) as exc:
        print(json.dumps({'status': 'failed', 'error': str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
