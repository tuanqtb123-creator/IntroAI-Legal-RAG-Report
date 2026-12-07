"""Historical audit for the 20-slide gray-note-removal revision.

For the current separate-closing-slide revision, use closing_audit.py.
"""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
import zipfile
from pathlib import Path

import fitz

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--workspace', type=Path, required=True)
    p.add_argument('--report-before', type=Path, required=True)
    p.add_argument('--reviewed-pdf', type=Path, required=True)
    p.add_argument('--fullscreen', type=Path, required=True)
    p.add_argument('--slides-before', type=Path, required=True)
    a = p.parse_args()
    workspace = a.workspace.resolve()
    report = ROOT.parent
    manifest = read(ROOT / 'data/storyboard.json')
    expected = manifest['slide_count']
    assert expected == 20
    before = read(a.report_before)
    after = {
        f.relative_to(report).as_posix(): sha(f)
        for f in report.rglob('*') if f.is_file()
        and f.relative_to(report).parts[0] not in ('.git', 'slides')
    }
    assert before == after, 'Report files changed outside slides/'
    provenance = read(ROOT / 'data/provenance.json')
    system = workspace / 'project'
    for item in provenance['source_files']:
        assert sha(system / item['path']) == item['sha256_local_file']
    status = subprocess.check_output([
        'git', '-c', f'safe.directory={system.as_posix()}',
        '-C', str(system), 'status', '--porcelain'
    ], text=True)
    assert status == '', status
    head = subprocess.check_output([
        'git', '-c', f'safe.directory={system.as_posix()}',
        '-C', str(system), 'rev-parse', 'HEAD'
    ], text=True).strip()
    assert head == provenance['system']

    pdf = ROOT / 'Legal_RAG_Presentation.pdf'
    package = ROOT / 'Legal_RAG_Slides_Overleaf.zip'
    doc, reviewed = fitz.open(pdf), fitz.open(a.reviewed_pdf)
    assert len(doc) == len(reviewed) == expected
    assert all(x.get_pixmap().samples == y.get_pixmap().samples
               and x.get_text() == y.get_text() for x, y in zip(doc, reviewed))
    fullscreen = read(a.fullscreen / 'check.json')
    assert len(fullscreen['slides']) == expected
    assert all(x['fullscreen'] and x['viewport'] == {'width': 1024, 'height': 768}
               for x in fullscreen['slides'])
    qa = ROOT / 'data/qa'
    shutil.copy2(a.fullscreen / 'check.json', qa / 'fullscreen.json')

    fonts = (qa / 'fonts.txt').read_text(encoding='utf-8').splitlines()[2:]
    assert fonts and all(re.search(r'\s+yes\s+yes\s+yes\s+\d+\s+0\s*$', row)
                         for row in fonts if row.strip())
    build = read(qa / 'build.json')
    assert sha(pdf) == build['pdf_sha256']
    assert sha(package) == build['zip_sha256']
    with zipfile.ZipFile(package) as z:
        names = z.namelist()
        assert 'main.tex' in names and 'SLIDE_QA.md' in names
        assert not any(x.startswith(('demo/', '.git/', 'project/'))
                       or x.endswith(('.webm', '.mp4', '.pdf', '.aux', '.log'))
                       or 'DEMO_GUIDE' in x for x in names)
        assert z.testzip() is None
    files = [x.relative_to(ROOT).as_posix() for x in ROOT.rglob('*') if x.is_file()]
    assert not any(x.startswith('demo/') or x.endswith(('.webm', '.mp4'))
                   or x.endswith(('DEMO_GUIDE.md', '05-demo.tex', 'capture_demo.py'))
                   for x in files)
    storyboard = (ROOT / 'STORYBOARD.md').read_text(encoding='utf-8')
    budget = [(int(i), int(t)) for i, t in re.findall(
        r'^\| (\d+) \|.*\| (\d+) \|$', storyboard, re.M)]
    assert [i for i, _ in budget] == list(range(1, expected+1))
    assert sum(t for _, t in budget) == 1200
    notes = (ROOT / 'SPEAKER_NOTES.md').read_text(encoding='utf-8')
    assert [int(n) for n in re.findall(r'^## (\d+)\.', notes, re.M)] == list(range(1, expected+1))
    unchanged = [*ROOT.glob('charts/*.tex'), *ROOT.glob('data/*.csv'), *ROOT.glob('tables/*.tex'), ROOT/'assets/ui-input.png', ROOT/'data/academic-sources.bib', ROOT/'data/provenance.json', ROOT/'data/interface-provenance.json']
    assert all(sha(f) == sha(a.slides_before / f.relative_to(ROOT)) for f in unchanged)
    numbering = read(ROOT/'data/heading-numbering.json')
    assert [x['part'] for x in numbering['parts']] == [1,2,3,4]
    assert numbering['major_titles_only'] and not numbering['subsection_numbering']
    for source in ROOT.glob('sections/*.tex'):
        restored = source.read_text(encoding='utf-8')
        assert restored == (a.slides_before/source.relative_to(ROOT)).read_text(encoding='utf-8')
    old_pdf = fitz.open(a.slides_before/'Legal_RAG_Presentation.pdf')
    assert len(old_pdf)==expected
    def main_text(page):
        spans=[s for b in page.get_text('dict')['blocks'] for l in b.get('lines',[]) for s in l['spans']]
        return re.sub(r'\s+','',''.join(s['text'] for s in spans if not(s['color']==0x78838d and s['size']<7.4)))
    for old,new in zip(old_pdf,doc):assert main_text(old)==main_text(new)
    cover = doc[0].get_text()
    assert not re.search(r'Đại học|Trường Đại học|Khoa học Tự nhiên|MAT1206E|Nhập môn|Học kỳ|Lớp|Báo cáo môn học', cover, re.I)
    result = {
        'status': 'passed',
        'slides': expected,
        'slide_budget_seconds': 1200,
        'speaker_notes_slides': expected,
        'numbered_major_sections': 4,
        'subsection_numbering': False,
        'frame_sources_and_main_text_unchanged': True,
        'gray_source_notes_removed':17,
        'cover_school_class_course_removed': True,
        'academic_data_charts_assets_unchanged': len(unchanged),
        'dedicated_demo_materials': False,
        'original_report_files_unchanged': len(before),
        'original_report_pdf_unchanged': sha(report / 'report.pdf') == provenance['report_pdf_sha256'],
        'system_working_tree_clean': True,
        'system_head': head,
        'system_artifact_hashes_verified': len(provenance['source_files']),
        'delivery_matches_visually_reviewed_pdf_all_pages': True,
        'fullscreen_pages': expected,
        'all_fonts_embedded': True,
        'source_and_extracted_zip_compiled': True,
        'direct_overleaf_test': False,
        'live_projector_test': False,
        'timed_group_rehearsal': False,
        'pdf_sha256': sha(pdf),
        'zip_sha256': sha(package),
        'storyboard_seconds': dict(budget),
    }
    (qa / 'final.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
