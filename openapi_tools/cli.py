# openapi_tools/cli.py

    import typer
    from importlib import import_module
    from openapi_tools.export import export_openapi_schema
    from openapi_tools.validate import validate_openapi_schema

    app = typer.Typer()

    @app.command()
    def export(app_path: str, out: str, yaml: bool = typer.Option(False, "--yaml", help="Export as YAML")):
        module_path, var_name = app_path.split(":")
        mod = import_module(module_path)
        fastapi_app = getattr(mod, var_name)
        output_path = export_openapi_schema(fastapi_app, out, as_yaml=yaml)
        typer.echo(f"✅ Schema exported to {output_path}")

    @app.command()
    def validate(path: str):
        validate_openapi_schema(path)
        typer.echo("✅ Schema is valid")

    if __name__ == "__main__":
        app()

@app.command()
def serve(schema_path: str, port: int = 8000):
    """
    Serve OpenAPI schema using Swagger/Redoc.
    """
    from openapi_tools.serve import create_docs_app
    import uvicorn
    app = create_docs_app(schema_path)
    uvicorn.run(app, host="0.0.0.0", port=port)

@app.command()
def batch_export(config: str, out_dir: str = "schemas", yaml: bool = False):
    """
    Export schemas for multiple FastAPI apps via config.
    """
    import yaml
    from openapi_tools.batch_export import batch_export
    data = yaml.safe_load(Path(config).read_text())
    output = batch_export(data["apps"], out_dir, as_yaml=yaml)
    for path in output:
        typer.echo(f"✅ Exported: {path}")

@app.command()
def introspect(path: str = "."):
    """
    Search for FastAPI apps in a project directory.
    """
    from openapi_tools.introspect import find_fastapi_apps
    matches = find_fastapi_apps(path)
    for m in matches:
        typer.echo(f"🧠 {m}")
