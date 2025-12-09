# openapi_tools/serve.py

    import json
    import yaml
    from pathlib import Path
    from fastapi import FastAPI
    from fastapi.openapi.docs import get_swagger_ui_html, get_redoc_html
    from fastapi.responses import JSONResponse
    from starlette.staticfiles import StaticFiles

    def load_schema(path: str):
        path = Path(path)
        if path.suffix == ".json":
            return json.loads(path.read_text())
        elif path.suffix in [".yaml", ".yml"]:
            return yaml.safe_load(path.read_text())
        else:
            raise ValueError("Unsupported schema format")

    def create_docs_app(schema_path: str):
        schema = load_schema(schema_path)
        app = FastAPI(docs_url=None, redoc_url=None)

        @app.get("/openapi.json")
        def get_spec():
            return JSONResponse(content=schema)

        @app.get("/docs", include_in_schema=False)
        def swagger_ui():
            return get_swagger_ui_html(openapi_url="/openapi.json", title="Swagger UI")

        @app.get("/redoc", include_in_schema=False)
        def redoc_ui():
            return get_redoc_html(openapi_url="/openapi.json", title="ReDoc")

        return app
