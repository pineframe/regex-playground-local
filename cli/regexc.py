#!/usr/bin/env python3
import re, sys, json

def run(pattern, flags_str, text):
    # simple helper; no backtracking tricks here
    flags = 0
    if 'i' in flags_str: flags |= re.IGNORECASE
    if 'm' in flags_str: flags |= re.MULTILINE
    if 's' in flags_str: flags |= re.DOTALL
    try:
        rx = re.compile(pattern, flags)
        matches = [{ 'match': m.group(0), 'span': m.span() } for m in rx.finditer(text)]
        return {'ok': True, 'count': len(matches), 'matches': matches}
    except re.error as e:
        return {'ok': False, 'error': str(e)}

def main():
    if len(sys.argv) < 3:
        print('usage: regexc PATTERN [flags=i,m,s] [file|-]')
        sys.exit(2)
    pattern = sys.argv[1]
    flags_str = sys.argv[2] if len(sys.argv) > 2 else ''
    target = sys.argv[3] if len(sys.argv) > 3 else '-'
    data = sys.stdin.read() if target == '-' else open(target, 'r', encoding='utf-8').read()
    out = run(pattern, flags_str, data)
    print(json.dumps(out, ensure_ascii=False))
    if not out.get('ok'): sys.exit(1)

if __name__ == '__main__':
    main()
