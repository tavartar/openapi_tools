# openapi_tools/batch_export.py

    import yaml
    import json
    from pathlib import Path
    from importlib import import_module
    from openapi_tools.export import export_openapi_schema

    def batch_export(apps: list[dict], out_dir: str, as_yaml: bool = False):
        output_paths = []
        out_path = Path(out_dir)
        out_path.mkdir(parents=True, exist_ok=True)

        for item in apps:
            ref = item["ref"]
            name = item.get("name") or ref.split(":")[0].split(".")[-1]
            module, var = ref.split(":")
            app = getattr(import_module(module), var)
            out_file = out_path / f"{name}.{'yaml' if as_yaml else 'json'}"
            export_openapi_schema(app, out_file, as_yaml=as_yaml)
            output_paths.append(str(out_file))

        return output_paths
