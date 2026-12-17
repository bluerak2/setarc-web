import base64, hashlib, json, zlib
EXPECT_IN = '473126b10e1b9a8daa9a483ff94d87afc60fdc2a33cfb1d0b48b4ae6baf9f452'
EXPECT_OUT = 'a036e7ff6bbb1f6c09bad29e6bfbd01d42fe805ec5ea3173ae081473068530bf'
src = open('index.html', encoding='utf-8').read()
assert hashlib.sha256(src.encode()).hexdigest() == EXPECT_IN, 'input hash mismatch'
hunks = json.loads(zlib.decompress(base64.b64decode(open('v544_patch.b64', 'rb').read())).decode())
lines = src.split('\n')
for i1, i2, new in reversed(hunks):
    lines[i1:i2] = new
out = '\n'.join(lines)
assert hashlib.sha256(out.encode()).hexdigest() == EXPECT_OUT, 'output hash mismatch'
open('index.html', 'w', encoding='utf-8').write(out)
print('v5.45 index rebuild OK', len(out))
