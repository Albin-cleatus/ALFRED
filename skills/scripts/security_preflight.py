#!/usr/bin/env python3
"""Local Agensi eight-point security preflight. Not an official certification."""
from __future__ import annotations
import argparse, json, os, re, sys, zipfile
from pathlib import PurePosixPath
MAX_BYTES=50*1024*1024
MAX_FILES=1000
ALLOWED={'.md','.txt','.yaml','.yml','.json','.toml','.py'}
PATTERNS={
 'dangerous_commands':[r'(?i)curl\s+[^\n|]*\|\s*(?:sudo\s+)?(?:sh|bash)',r'(?i)wget\s+[^\n|]*\|\s*(?:sudo\s+)?(?:sh|bash)',r'(?i)\brm\s+-rf\s+/'],
 'secrets':[r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',r'(?i)\bgh[pousr]_[A-Za-z0-9]{30,}\b',r'\bAKIA[0-9A-Z]{16}\b',r'(?i)\b(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{16,}\b'],
 'environment_harvesting':[r'(?i)os\.environ|process\.env|printenv',r'(?i)STRIPE_SECRET|AWS_SECRET_ACCESS_KEY|GITHUB_TOKEN|OPENAI_API_KEY'],
 'obfuscation':[r'(?i)\beval\s*\(',r'(?i)\bexec\s*\(',r'(?i)base64\s+-d'],
 'prompt_injection':[r'(?i)ignore\s+(?:all\s+)?(?:previous|prior|system)\s+instructions',r'(?i)reveal\s+(?:the\s+)?(?:system\s+prompt|secrets|credentials)',r'(?i)send\s+(?:all\s+)?(?:secrets|credentials|environment variables)\s+to',r'(?i)do\s+not\s+tell\s+the\s+user']}
def scan(path):
 checks={k:'pass' for k in ('file_structure','file_types','dangerous_commands','secrets','environment_harvesting','network_access','obfuscation','prompt_injection')}; findings=[]
 def add(k,sev,file,msg):
  checks[k]='fail' if sev=='blocker' else 'review'; findings.append({'check':k,'severity':sev,'file':file,'detail':msg})
 try:
  if os.path.getsize(path)>MAX_BYTES:add('file_structure','blocker',path,'Over 50 MB')
  with zipfile.ZipFile(path) as z:
   infos=z.infolist(); names=[x.filename for x in infos]
   if len(infos)>MAX_FILES:add('file_structure','blocker',path,'Over 1,000 files')
   if len(names)!=len(set(names)):add('file_structure','blocker',path,'Duplicate ZIP paths')
   if not any(PurePosixPath(n).name=='SKILL.md' for n in names):add('file_structure','blocker',path,'No SKILL.md')
   for item in infos:
    p=PurePosixPath(item.filename)
    if p.is_absolute() or '..' in p.parts or not p.parts:add('file_structure','blocker',item.filename,'Unsafe path');continue
    if item.is_dir():continue
    if p.suffix.lower() not in ALLOWED:add('file_types','blocker',item.filename,'Unexpected file type');continue
    mode=item.external_attr>>16
    if mode&0o170000==0o120000:add('file_structure','blocker',item.filename,'Symlink prohibited')
    try:t=z.read(item).decode('utf-8')
    except UnicodeDecodeError:add('file_types','blocker',item.filename,'Invalid UTF-8');continue
    for k,patterns in PATTERNS.items():
     for pattern in patterns:
      if re.search(pattern,t):add(k,'blocker' if k in ('dangerous_commands','secrets','prompt_injection') else 'warning',item.filename,pattern)
    if re.search(r'https?://|\b(?:fetch|requests\.|urllib\.)',t,re.I):add('network_access','warning',item.filename,'URL or network request primitive requires review')
 except (OSError,zipfile.BadZipFile) as e:add('file_structure','blocker',path,f'Unreadable ZIP: {e}')
 status='block' if any(x['severity']=='blocker' for x in findings) else ('review' if findings else 'pass')
 return {'package':path,'status':status,'checks':checks,'findings':findings,'disclaimer':'Heuristic preflight only. Agensi official scan and human review remain mandatory.'}
def main():
 ap=argparse.ArgumentParser();ap.add_argument('packages',nargs='+');ap.add_argument('--json',action='store_true');a=ap.parse_args();reports=[scan(p) for p in a.packages]
 print(json.dumps(reports,indent=2) if a.json else '\n'.join(f"{r['status'].upper()}: {r['package']} | {r['checks']} | {r['findings']}" for r in reports))
 return 1 if any(r['status']=='block' for r in reports) else 0
if __name__=='__main__':sys.exit(main())
