# The recogniser's words for a voice pack (18 Dec 2026, local draft step; scripts/voice-pack.mjs): the same faster-whisper model, settings and word split as
# Output QA (scripts/qa/output-qa.py transcribe), run on the narration alone. A session cannot fetch the model, so the Draft workflow's voice-only run makes this
# file and ships it in the pack; scripts/draft.mjs --local hands it to Output QA (OQA_HEARD) for PACE, ENDING and the voice-timed checks.
#   python3 scripts/voice/heard.py <narration.wav> <heard.json>
import importlib.util, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
QA = os.path.join(HERE, '..', 'qa')
sys.path.insert(0, QA)
spec = importlib.util.spec_from_file_location('output_qa', os.path.join(QA, 'output-qa.py'))
oqa = importlib.util.module_from_spec(spec); spec.loader.exec_module(oqa)

if __name__ == '__main__':
    wav, out = sys.argv[1:3]
    heard = oqa.transcribe(wav)
    json.dump([list(h) for h in heard], open(out, 'w'))
    print(f'heard: {len(heard)} words from {wav}')
