# 🧩 openapi_tools

    **Reusable toolkit for managing OpenAPI schemas** from any FastAPI project.

    Designed to support:
    - Schema export (JSON/YAML)
    - Swagger / ReDoc serving
    - Introspection of apps
    - Batch export for multi-service projects

    > 🔄 This tool is designed for reusability across GitHub managers, AI platforms, and API-based integrations.

    ---

    ## 📦 Installation

    You can install it locally or as editable in a virtual environment:

    ```bash
    python3 -m venv .env
    source .env/bin/activate
    pip install -e .
    ```

    ⚙️ Required dependencies are managed in `setup.cfg`.

    ---

    ## 🚀 CLI Usage

    All commands are exposed via:

    ```bash
    python -m openapi_tools.cli [command]
    ```

    ### 🔄 Export schema from a FastAPI app

    ```bash
    python -m openapi_tools.cli export gh_manager.api:app --out openapi.yaml --yaml
    ```

    ### 🧠 Introspect FastAPI apps

    ```bash
    python -m openapi_tools.cli introspect /path/to/your/project
    ```

    ### 📤 Batch export

    ```yaml
    # apps.yaml
    apps:
      - ref: gh_manager.api:app
        name: gh_manager
      - ref: ai_manager.api:app
        name: ai_api
    ```

    ```bash
    python -m openapi_tools.cli batch-export apps.yaml --out schemas --yaml
    ```

    ### 🌐 Serve docs (Swagger/Redoc)

    ```bash
    python -m openapi_tools.cli serve openapi.yaml
    ```

    Then open:
    - Swagger UI → http://localhost:8000/docs
    - Redoc → http://localhost:8000/redoc

    ---

    ## 🛠 Roadmap

    - ✅ Phase 0: Project scaffolding
    - ✅ Phase 1: Core schema export & validation
    - ✅ Phase 2: Serve docs
    - ✅ Phase 3: Introspection + batch export
    - ✅ Phase 4: Final polish (this file!)

    ---

    ## 👋 License

    MIT
