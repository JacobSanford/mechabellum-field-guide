from mfg import REPO_ROOT
from mfg.validate import validate

from .conftest import edit_yaml


def errors_for(data):
    return "\n".join(validate(data))


def test_repository_dataset_is_valid():
    assert validate(REPO_ROOT / "data") == []


def test_schema_rejects_unquoted_version(data):
    def fn(doc):
        doc[0]["validated_through"] = 2.1

    edit_yaml(data / "matchups" / "fang.yaml", fn)
    assert "validated_through" in errors_for(data)


def test_unknown_unit(data):
    def fn(doc):
        doc[0]["object"] = "not-a-unit"

    edit_yaml(data / "matchups" / "fang.yaml", fn)
    assert "object 'not-a-unit' has no data/units file" in errors_for(data)


def test_unknown_tech(data):
    def fn(doc):
        doc[0]["techs"]["subject"] = ["fang/laser-eyes"]

    edit_yaml(data / "matchups" / "fang.yaml", fn)
    assert "unknown tech 'fang/laser-eyes'" in errors_for(data)


def test_duplicate_pair(data):
    def fn(doc):
        dup = dict(doc[0], id="fang-vs-phoenix-again")
        doc.append(dup)

    edit_yaml(data / "matchups" / "fang.yaml", fn)
    assert "a second claim for fang vs phoenix" in errors_for(data)


def test_both_directions_favorable(data):
    def fn(doc):
        doc.append(
            {
                **doc[0],
                "id": "phoenix-vs-fang",
                "subject": "phoenix",
                "object": "fang",
                "techs": {},
            }
        )

    edit_yaml(data / "matchups" / "phoenix.yaml", fn)
    assert "fang vs phoenix and phoenix vs fang are both favorable" in errors_for(data)


def test_high_confidence_needs_two_publishers(data):
    def fn(doc):
        doc[0]["evidence"] = [{"source": "mm-phoenix", "checked": "2026-12-05"}]

    edit_yaml(data / "matchups" / "fang.yaml", fn)
    assert "needs evidence from two or more publishers" in errors_for(data)


def test_claim_needs_conditions(data):
    def fn(doc):
        doc[0].pop("favorable_when")
        doc[0].pop("weaker_when")

    edit_yaml(data / "matchups" / "fang.yaml", fn)
    assert "needs favorable_when/weaker_when" in errors_for(data)


def test_validated_through_must_exist(data):
    def fn(doc):
        doc[0]["validated_through"] = "9.9"

    edit_yaml(data / "matchups" / "fang.yaml", fn)
    assert "validated_through '9.9' has no file" in errors_for(data)


def test_claim_in_wrong_file(data):
    def fn(doc):
        doc[0]["subject"] = "mustang"
        doc[0]["techs"] = {}
        doc[0]["id"] = "moved"

    edit_yaml(data / "matchups" / "fang.yaml", fn)
    assert "belongs in mustang.yaml" in errors_for(data)
