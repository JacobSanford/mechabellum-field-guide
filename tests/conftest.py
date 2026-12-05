import shutil
from pathlib import Path

import pytest
import yaml

from mfg import REPO_ROOT


@pytest.fixture
def data(tmp_path: Path) -> Path:
    """A writable copy of the real dataset."""
    dest = tmp_path / "data"
    shutil.copytree(REPO_ROOT / "data", dest)
    return dest


def edit_yaml(path: Path, fn):
    doc = yaml.safe_load(path.read_text(encoding="utf-8"))
    doc = fn(doc) or doc
    path.write_text(yaml.safe_dump(doc, sort_keys=False), encoding="utf-8")
