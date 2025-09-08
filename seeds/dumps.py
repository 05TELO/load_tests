from pathlib import Path

from seeds.schema.result import SeedsResult


def save_seeds_result(result: SeedsResult, scenario: str):
    dumps_dir = Path("dumps")
    dumps_dir.mkdir(exist_ok=True)

    seeds_file = dumps_dir / f"{scenario}_seeds.json"
    seeds_file.write_text(result.model_dump_json(), encoding="utf-8")
