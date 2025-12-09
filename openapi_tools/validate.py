# openapi_tools/validate.py

    import json
    import yaml
    from pathlib import Path
    from openapi_spec_validator import validate_spec

    def validate_openapi_schema(schema_path: str):
        path = Path(schema_path)
        data = None

        if path.suffix == ".json":
            data = json.loads(path.read_text())
        elif path.suffix in (".yml", ".yaml"):
            data = yaml.safe_load(path.read_text())
        else:
            raise ValueError("Unsupported file format. Use .json, .yml, or .yaml")

        validate_spec(data)
        return True
