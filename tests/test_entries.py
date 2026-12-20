"""Smoke checks: entries have pages, ids stay unique."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load():
    with open(os.path.join(ROOT, 'data', 'entries.json')) as f:
        return json.load(f)

def test_min_entries():
    assert len(load()) >= 20

def test_pages_exist():
    missing = [e['slug'] for e in load()
               if not os.path.exists(os.path.join(ROOT, 'entries', e['slug'] + '.html'))]
    assert not missing, missing[:5]

def test_ids_unique():
    ids = [e['id'] for e in load()]
    assert len(ids) == len(set(ids))

if __name__ == '__main__':
    test_min_entries(); test_pages_exist(); test_ids_unique(); print('ok')
