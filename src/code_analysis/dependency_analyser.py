
import json
from pathlib import Path

from src.utils.config import REPO_DIR, PROCESSED_DIR


def load_analysis():
    input_file = PROCESSED_DIR / "code_analysis.json"

    with open(input_file, "r", encoding="utf-8") as file:
        return json.load(file)


def get_module_name(file_path):
    relative_path = Path(file_path).relative_to(REPO_DIR)

    # Convert file path into Python module notation
    module_name = str(relative_path.with_suffix("")).replace("\\", ".")

    if module_name.endswith(".__init__"):
        module_name = module_name[:-9]

    return module_name


def analyze_dependencies():
    analysis_data = load_analysis()

    # Map module names to their corresponding files
    module_map = {}

    for item in analysis_data:
        module_name = get_module_name(Path(item["file"]))

        module_map[module_name] = item["file"]

        # Also support imports using the filename without package prefix
        module_map[Path(item["file"]).stem] = item["file"]

    dependencies = []

    external_dependencies = set()

    for item in analysis_data:
        source_file = item["file"]

        for import_info in item["imports"]:
            imported_module = import_info.get("module", "")

            if not imported_module:
                continue

            target_file = module_map.get(imported_module)

            # Check whether imported module belongs to this repository
            if target_file:
                dependencies.append({
                    "source_file": source_file,
                    "target_file": target_file,
                    "imported_module": imported_module,
                    "relationship": "IMPORTS"
                })

            else:
                # Extract external package/module name
                external_dependencies.add(
                    imported_module.split(".")[0]
                )

    result = {
        "dependencies": dependencies,
        "external_dependencies": sorted(external_dependencies)
    }

    output_file = PROCESSED_DIR / "dependencies.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(result, file, indent=4, ensure_ascii=False)

    print(f"Internal dependencies found: {len(dependencies)}")
    print(f"External modules found: {len(external_dependencies)}")
    print(f"Output saved to: {output_file}")

    return result


if __name__ == "__main__":
    analyze_dependencies()
