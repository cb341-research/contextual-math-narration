"""Fetch pinned public MathReader weights into a separate cache. AI author: Codex (OpenAI)."""
import hashlib
import json
import pathlib
import shutil
import sys
import urllib.request

MODEL = 'Hyeonsieun/GTtoNT_addmoretoken_ver2'
REVISION = '49d71c2d8c7649b17e2f5afcbd3bdd5360ce8b2f'
DEST = pathlib.Path(sys.argv[1])
DEST.mkdir(parents=True, exist_ok=True)
url = f'https://huggingface.co/api/models/{MODEL}/revision/{REVISION}?blobs=true'
with urllib.request.urlopen(url,timeout=20) as response:
    info=json.load(response)
assert info['sha']==REVISION
for item in info['siblings']:
    name=item['rfilename']
    if name.startswith('.') or name=='README.md':
        continue
    dest=DEST/name
    if not dest.exists():
        partial=dest.with_suffix(dest.suffix+'.part')
        print('fetch',name,item['size'],flush=True)
        with urllib.request.urlopen(f'https://huggingface.co/{MODEL}/resolve/{REVISION}/{name}',timeout=30) as response, partial.open('wb') as output:
            shutil.copyfileobj(response,output,1024*1024)
        partial.replace(dest)
    if dest.stat().st_size!=item['size']:
        raise ValueError(f'Size mismatch for {dest}')
    digest=hashlib.sha256(dest.read_bytes()).hexdigest()
    if 'lfs' in item and digest!=item['lfs']['sha256']:
        raise ValueError(f'Hash mismatch for {dest}')
    print(name,digest,flush=True)
