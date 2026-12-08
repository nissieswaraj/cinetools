"""Basic Fountain screenplay analysis."""
import argparse
import json
import re
from collections import Counter
from pathlib import Path


def analyze(script):
    scenes = []
    dialogue = Counter()
    speaker = None
    for raw in script.splitlines():
        line = raw.strip()
        if not line:
            speaker = None
        elif re.match(r'^(INT\.|EXT\.|INT/EXT\.|I/E\.)', line, re.I):
            scenes.append({'heading': line, 'characters': []})
            speaker = None
        elif scenes and speaker is None and re.fullmatch(r'[A-Z][A-Z0-9 .\-\']{0,39}(?: \([A-Z.]+\))?', line) and not line.endswith(':'):
            speaker = re.sub(r'\s*\([^)]*\)$', '', line)
            if speaker not in scenes[-1]['characters']:
                scenes[-1]['characters'].append(speaker)
        elif speaker and not line.startswith('('):
            dialogue[speaker] += len(line.split())
    return {'scene_count': len(scenes), 'scenes': scenes, 'dialogue_words': dict(dialogue)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('screenplay', type=Path)
    args = parser.parse_args()
    print(json.dumps(analyze(args.screenplay.read_text(encoding='utf-8')), indent=2))


if __name__ == '__main__':
    main()
