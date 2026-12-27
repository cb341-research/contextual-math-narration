"""Local macOS TTS substitution on actual MathReader T5 text. AI author: Codex (OpenAI)."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import time

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--results',type=Path,required=True)
parser.add_argument('--output-dir',type=Path,required=True)
args=parser.parse_args()
raw=args.results.read_bytes()
results=json.loads(raw)
args.output_dir.mkdir(parents=True,exist_ok=True)
records=[]
for row in results['results']:
    if row['case_id'] not in ('c01','c04','c10') or row['scope']!='prior' or row['status']!='ok':
        continue
    # The formula-only translation segment is the actual model output. Preceding prose remains separate.
    text=next(s for source,s in zip(row['split_segments'],row['segments_after_translation']) if source.startswith('\\(')).strip()
    filename=row['case_id']+'-en-mathreader-t5.m4a'
    destination=args.output_dir/filename
    with tempfile.TemporaryDirectory(prefix='mathreader-speech-') as scratch:
        aiff=Path(scratch)/'sample.aiff'
        start=time.perf_counter()
        subprocess.run(['say','-v','Daniel','-r','175','-o',str(aiff),text],check=True)
        synthesis_ms=(time.perf_counter()-start)*1000
        probe=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','json',str(aiff)],capture_output=True,text=True,check=True)
        duration=float(json.loads(probe.stdout)['format']['duration'])
        if duration<=0:
            raise ValueError('Empty audio. macOS say may require native speech service access.')
        subprocess.run(['ffmpeg','-v','error','-y','-i',str(aiff),'-metadata','artist=Codex (OpenAI), AI assistant','-metadata','comment=Local macOS Daniel speech from MathReader T5 candidate','-c:a','aac','-b:a','80k',str(destination)],check=True)
    records.append({'case_id':row['case_id'],'filename':filename,'transcript':text,'voice':'Daniel (en_GB)',
                    'rate_words_per_minute':175,'provider':'macOS say (local); substitution for upstream NVIDIA VITS',
                    'synthesis_ms':synthesis_ms,'duration_seconds':duration,'sha256':hashlib.sha256(destination.read_bytes()).hexdigest()})
manifest={'attribution':'AI assistant: Codex (OpenAI)','results_sha256':hashlib.sha256(raw).hexdigest(),
          'status':'conceptual local speech synthesis substitute; not upstream MathReader audio','samples':records}
(args.output_dir/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(manifest,ensure_ascii=False,indent=2))
