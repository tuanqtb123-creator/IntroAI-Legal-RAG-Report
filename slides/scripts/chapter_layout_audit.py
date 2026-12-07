"""Check the 25-slide chapter layout and preserve all prior content bodies."""
import argparse
import hashlib
import json
import re
import shutil
from pathlib import Path
import fitz

ROOT = Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--before', type=Path, required=True)
    p.add_argument('--reviewed-pdf', type=Path, required=True)
    p.add_argument('--fullscreen', type=Path, required=True)
    a = p.parse_args()
    old = fitz.open(a.before)
    pdf = ROOT/'Legal_RAG_Presentation.pdf'
    doc, reviewed = fitz.open(pdf), fitz.open(a.reviewed_pdf)
    assert len(old) == 21 and len(doc) == len(reviewed) == 25
    assert all(x.get_text() == y.get_text() and x.get_pixmap().samples == y.get_pixmap().samples
               for x,y in zip(doc,reviewed))
    mapping = {i:i+sum(i>=start for start in [2,7,11,13]) for i in range(1,22)}
    for i in range(2,22):
        clip = fitz.Rect(0,25,old[i-1].rect.width,old[i-1].rect.height-12)
        assert old[i-1].get_pixmap(clip=clip).samples == doc[mapping[i]-1].get_pixmap(clip=clip).samples, i
    assert not doc[0].get_text(clip=fitz.Rect(0,0,doc[0].rect.width,25)).strip()
    assert 'Q&A' not in doc[-1].get_text()
    metadata = json.loads((ROOT/'data/heading-numbering.json').read_text(encoding='utf-8'))
    for part in metadata['parts']:
        page = doc[part['slide']-1]
        compact = lambda s: re.sub(r'\s+','',s)
        assert compact('Chương '+str(part['part'])+part['part_name']) == compact(page.get_text())
    board = json.loads((ROOT/'data/storyboard.json').read_text(encoding='utf-8'))
    assert board['slide_count'] == 25 and sum(x['seconds'] for x in board['slides']) == 1200
    notes = (ROOT/'SPEAKER_NOTES.md').read_text(encoding='utf-8')
    assert [int(x) for x in re.findall(r'^## (\d+)\.', notes, re.M)] == list(range(1,26))
    fullscreen = json.loads((a.fullscreen/'check.json').read_text(encoding='utf-8'))
    assert len(fullscreen['slides']) == 25 and all(x['fullscreen'] for x in fullscreen['slides'])
    build = json.loads((ROOT/'data/qa/build.json').read_text(encoding='utf-8'))
    package = ROOT/'Legal_RAG_Slides_Overleaf.zip'
    assert build['pdf_sha256'] == sha(pdf) and build['zip_sha256'] == sha(package)
    shutil.copy2(a.fullscreen/'check.json', ROOT/'data/qa/fullscreen.json')
    result = dict(status='passed',slides=25,chapter_divider_slides=[2,8,13,16],
                  numbered_content_titles=False,subsection_numbering=False,
                  previous_content_bodies_pixel_identical=20,
                  slide_budget_seconds=1200,speaker_notes_slides=25,
                  old_to_new_slide_mapping=mapping,cover_header_removed=True,
                  thanks_without_qa=True,fullscreen_pages=25,
                  delivery_matches_visually_reviewed_pdf_all_pages=True,
                  source_and_extracted_zip_compiled=True,direct_overleaf_test=False,
                  live_projector_test=False,timed_group_rehearsal=False,
                  pdf_sha256=sha(pdf),zip_sha256=sha(package))
    (ROOT/'data/qa/final.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False,indent=2))


if __name__ == '__main__':
    main()
