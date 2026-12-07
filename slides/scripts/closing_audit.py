"""Historical audit: validate 21 closing slides against a 20-page PDF.

Run after package.py and fullscreen_qa.py. No benchmark or inference is run.
For the current 25-slide revision, use chapter_layout_audit.py.
"""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
from pathlib import Path

import fitz

ROOT = Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--before', type=Path, required=True)
    parser.add_argument('--baseline-commit', required=True)
    parser.add_argument('--reviewed-pdf', type=Path, required=True)
    parser.add_argument('--fullscreen', type=Path, required=True)
    args = parser.parse_args()
    report = ROOT.parent
    pdf = ROOT/'Legal_RAG_Presentation.pdf'
    package = ROOT/'Legal_RAG_Slides_Overleaf.zip'
    old, new, reviewed = map(fitz.open, [args.before, pdf, args.reviewed_pdf])
    assert len(old) == 20 and len(new) == len(reviewed) == 21
    # Only the denominator in each footer may change on slides 1-19.
    for i in range(19):
        clip = fitz.Rect(0, 0, new[i].rect.width, new[i].rect.height-12)
        assert old[i].get_pixmap(clip=clip).samples == new[i].get_pixmap(clip=clip).samples, i+1
    assert all(a.get_text() == b.get_text() and a.get_pixmap().samples == b.get_pixmap().samples
               for a, b in zip(new, reviewed))
    assert 'Kết luận và hướng phát triển' in new[19].get_text()
    assert 'Xin cảm ơn' not in new[19].get_text()
    assert 'Xin cảm ơn' in new[20].get_text() and 'Q&A' not in new[20].get_text()
    compact = lambda text: re.sub(r'\s+', '', text)
    for phrase in ['Kết quả đạt được', 'Giới hạn', 'Hướng phát triển', 'test độc lập']:
        assert compact(phrase) in compact(new[19].get_text()), phrase
    board = json.loads((ROOT/'data/storyboard.json').read_text(encoding='utf-8'))
    assert board['slide_count'] == len(board['slides']) == 21
    assert sum(s['seconds'] for s in board['slides']) == board['budget_seconds'] == 1200
    notes = (ROOT/'SPEAKER_NOTES.md').read_text(encoding='utf-8')
    assert [int(x) for x in re.findall(r'^## (\d+)\.', notes, re.M)] == list(range(1,22))
    fullscreen = json.loads((args.fullscreen/'check.json').read_text(encoding='utf-8'))
    assert len(fullscreen['slides']) == 21
    assert all(s['fullscreen'] and s['viewport'] == dict(width=1024,height=768)
               for s in fullscreen['slides'])
    # Compare Git blobs, honoring the checkout's CRLF normalization.
    git = ['git', '-c', f'safe.directory={report.as_posix()}', '-C', str(report)]
    paths = subprocess.check_output(git+['ls-tree','-r','--name-only',args.baseline_commit],text=True).splitlines()
    preserved = [p for p in paths if p != 'README.md' and not p.startswith('slides/')]
    preserved += [p for p in paths if p.startswith(('slides/charts/','slides/figures/','slides/assets/','slides/tables/'))
                  or (p.startswith('slides/data/') and not p.startswith('slides/data/qa/')
                      and p != 'slides/data/storyboard.json')]
    for path in preserved:
        before = subprocess.check_output(git+['rev-parse',f'{args.baseline_commit}:{path}']).strip()
        current = subprocess.check_output(git+['hash-object',f'--path={path}',path]).strip()
        assert before == current, path
    build = json.loads((ROOT/'data/qa/build.json').read_text(encoding='utf-8'))
    assert build['pages'] == 21 and build['source_and_zip_text_and_render_identical']
    assert sha(pdf) == build['pdf_sha256'] and sha(package) == build['zip_sha256']
    result = dict(status='passed', slides=21, slide_budget_seconds=1200,
                  speaker_notes_slides=21, numbered_major_sections=4,
                  subsection_numbering=False, unchanged_slides_except_footer=list(range(1,20)),
                  conclusion_slide=20, separate_thanks_slide=21,
                  report_and_scientific_resources_preserved=len(preserved),
                  baseline_commit=args.baseline_commit,
                  fullscreen_pages=21, delivery_matches_visually_reviewed_pdf_all_pages=True,
                  source_and_extracted_zip_compiled=True, direct_overleaf_test=False,
                  live_projector_test=False, timed_group_rehearsal=False,
                  pdf_sha256=sha(pdf), zip_sha256=sha(package))
    shutil.copy2(args.fullscreen/'check.json', ROOT/'data/qa/fullscreen.json')
    (ROOT/'data/qa/final.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False,indent=2))


if __name__ == '__main__':
    main()
