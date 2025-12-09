# openapi_tools/export.py

    import yaml
    from fastapi import FastAPI
    from pathlib import Path

    def export_openapi_schema(app: FastAPI, output_path: str, as_yaml: bool = False):
        schema = app.openapi()
        path = Path(output_path)

        if as_yaml:
            with path.open("w") as f:
                yaml.dump(schema, f, sort_keys=False)
        else:
            path.write_text(app.openapi_json(indent=2))
        return path
