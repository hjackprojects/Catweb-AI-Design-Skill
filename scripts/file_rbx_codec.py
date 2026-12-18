#!/usr/bin/env python3
"""Strict File.rbx text codec derived from the supplied Catweb script."""
import argparse
import json
from pathlib import Path
import re
import sys

TABLE = json.loads((Path(__file__).resolve().parent.parent / 'references' / 'codec-table.json').read_text(encoding='utf-8'))['entries']
DECODE = {entry['code']: entry['character'] for entry in TABLE}
ENCODE = {entry['character']: entry['code'] for entry in reversed(TABLE) if len(entry['character']) == 1}


def encode(text):
    """Use the earliest code for each single character; reject lossy conversion."""
    missing = [(i, c) for i, c in enumerate(text) if c not in ENCODE]
    if missing:
        preview = ', '.join(f'{c!r} (U+{ord(c):04X}) at {i}' for i, c in missing[:8])
        raise ValueError('Unsupported characters: ' + preview + '. Use --json for JSON Unicode escapes.')
    return '0' + '0'.join(ENCODE[c] for c in text) + '0' if text else ''


def decode(data):
    """Decode an exact zero-delimited numeric payload; preserve ordinary spaces."""
    if data == '':
        return ''
    if not re.fullmatch(r'0[1-9]+(?:0[1-9]+)*0', data):
        raise ValueError('Expected zero-delimited codes, e.g. 0310320. Empty input encodes empty text.')
    result = []
    for i, token in enumerate(data[1:-1].split('0')):
        if token not in DECODE:
            raise ValueError(f'Unknown code {token!r} at token {i}; this export defines codes only through 264.')
        result.append(DECODE[token])
    return ''.join(result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('operation', choices=['encode', 'decode'])
    parser.add_argument('input', nargs='?', default='-', help='UTF-8 input file, or - for stdin')
    parser.add_argument('-o', '--output', default='-', help='Output file, or - for stdout')
    parser.add_argument('--json', action='store_true', help='Encode parsed JSON as compact ASCII JSON; validate decoded JSON')
    args = parser.parse_args()
    try:
        data = sys.stdin.buffer.read().decode('utf-8-sig') if args.input == '-' else Path(args.input).read_bytes().decode('utf-8-sig')
        if args.operation == 'encode':
            if args.json:
                data = json.dumps(json.loads(data), ensure_ascii=True, separators=(',', ':'), allow_nan=False)
            result = encode(data)
        else:
            # A terminal line ending is accepted; other whitespace is not ignored.
            result = decode(data.removesuffix('\r\n').removesuffix('\n'))
            if args.json:
                json.loads(result)
        if args.output == '-':
            sys.stdout.buffer.write(result.encode('utf-8'))
        else:
            Path(args.output).write_bytes(result.encode('utf-8'))
    except (ValueError, OSError, UnicodeError) as exc:
        parser.exit(2, f'Error: {exc}\n')


if __name__ == '__main__':
    main()
