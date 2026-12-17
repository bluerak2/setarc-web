#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""unified diff 적용기 (patch 명령 없이 동작)
   사용: python3 v549_apply_patch.py <원본.html> <patch.diff> <출력.html>
   · 헝크의 context 줄을 원본에서 그대로 확인하며 적용한다(한 줄이라도 어긋나면 실패).
"""
import sys

src_path, patch_path, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
src = open(src_path, encoding='utf-8', newline='').read()
lines = src.split('\n')
# split('\n') 은 마지막 개행 뒤 빈 문자열을 남긴다 — 파일이 개행으로 끝나면 마지막 원소는 ''
trailing_nl = src.endswith('\n')
if trailing_nl:
    lines = lines[:-1]


def read_hunks(path):
    hunks = []
    cur = None
    with open(path, encoding='utf-8', newline='') as f:
        for raw in f:
            line = raw.rstrip('\n')
            if line.startswith('@@'):
                import re
                m = re.match(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@', line)
                start = int(m.group(1))
                cur = {'start': start, 'rows': []}
                hunks.append(cur)
            elif cur is not None and line[:1] in (' ', '-', '+'):
                cur['rows'].append((line[:1], line[1:]))
    return hunks


hunks = read_hunks(patch_path)
out = []
pos = 0  # 0-based index into lines
for h in hunks:
    target = h['start'] - 1
    # context/삭제 줄의 위치를 찾는다 (앞쪽 여유를 두고 exact match)
    ctx = [t for op, t in h['rows'] if op in (' ', '-')]
    k = target
    if ctx:
        probe = ctx[0]
        while k < len(lines) and lines[k] != probe:
            k += 1
        if k >= len(lines):
            raise SystemExit('[FAIL] 헝크 시작 줄을 찾지 못했습니다: %r' % probe[:60])
        # 헝크 앞부분 context 를 그대로 복사
        while pos < k:
            out.append(lines[pos])
            pos += 1
    for op, text in h['rows']:
        if op == ' ':
            if pos >= len(lines) or lines[pos] != text:
                raise SystemExit('[FAIL] context 불일치: 기대 %r 실제 %r' % (text[:60], (lines[pos][:60] if pos < len(lines) else None)))
            out.append(lines[pos])
            pos += 1
        elif op == '-':
            if pos >= len(lines) or lines[pos] != text:
                raise SystemExit('[FAIL] 삭제 줄 불일치: %r' % (text[:60]))
            pos += 1
        else:
            out.append(text)
while pos < len(lines):
    out.append(lines[pos])
    pos += 1

result = '\n'.join(out) + ('\n' if trailing_nl else '')
open(out_path, 'w', encoding='utf-8', newline='').write(result)
print('patched ->', out_path, len(result), 'chars')
