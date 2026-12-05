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


def _by_id(doc, record_id):
    return next(r for r in doc if r["id"] == record_id)


def test_chain_step_must_belong_to_the_unit_made_before_it(data):
    def fn(doc):
        _by_id(doc, "vulcan-marksman-fang")["steps"][1] = "fortress/fang-production"

    edit_yaml(data / "tech-synergies.yaml", fn)
    assert "must be a tech of 'marksman', the unit made before it" in errors_for(data)


def test_upgrade_ref_on_wrong_unit(data):
    def fn(doc):
        _by_id(doc, "heavy-single-target")["upgrades"]["melting-point"] = ["vulcan/best-partner"]

    edit_yaml(data / "intents.yaml", fn)
    assert "belongs to 'vulcan', expected 'melting-point'" in errors_for(data)


def test_upgrades_for_unit_the_record_does_not_recommend(data):
    def fn(doc):
        _by_id(doc, "heavy-single-target")["upgrades"]["wasp"] = ["wasp/jump-drive"]

    edit_yaml(data / "intents.yaml", fn)
    assert "upgrades for 'wasp', which this record does not recommend" in errors_for(data)


def test_duplicate_buy_order(data):
    def fn(doc):
        for t in doc["techs"]:
            if t.get("order") == 2:
                t["order"] = 1

    edit_yaml(data / "techs" / "marksman.yaml", fn)
    assert "marksman tech order: duplicate id 1" in errors_for(data)


def test_confirmed_needs_more_than_player_reports(data):
    def fn(doc):
        r = _by_id(doc, "vulcan-best-partner")
        r["evidence"] = [{"source": "steam-thread-spawning-rules", "checked": "2026-12-05"}]
        r["confidence"] = "low"

    edit_yaml(data / "tech-synergies.yaml", fn)
    assert "works confirmed needs a source other than player reports" in errors_for(data)


def test_player_reports_do_not_count_as_publishers(data):
    def fn(doc):
        r = _by_id(doc, "vulcan-best-partner")
        r["evidence"] = [
            {"source": "wikigg-vulcan", "checked": "2026-12-05"},
            {"source": "steam-thread-spawning-rules", "checked": "2026-12-05"},
        ]

    edit_yaml(data / "tech-synergies.yaml", fn)
    assert "needs evidence from two or more publishers" in errors_for(data)


def test_recommended_unit_needs_techs_file(data):
    (data / "techs" / "sledgehammer.yaml").unlink()
    assert "sledgehammer: recommended by the guide but has no data/techs/sledgehammer.yaml" in (
        errors_for(data)
    )


def test_unknown_icon_glyph(data):
    def fn(doc):
        doc["techs"][0]["icon"] = {"glyph": "laser-eyes"}

    edit_yaml(data / "techs" / "marksman.yaml", fn)
    assert "unknown icon glyph 'laser-eyes'" in errors_for(data)
