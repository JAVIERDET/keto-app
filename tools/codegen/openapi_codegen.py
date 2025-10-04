import pathlib

root = pathlib.Path(__file__).resolve().parents[2]
spec = root / "packages" / "contracts" / "openapi" / "keto.yaml"

mobile_out = root / "apps" / "mobile" / "src" / "api"
api_out = root / "apps" / "api" / "app" / "contracts_py"

mobile_out.mkdir(parents=True, exist_ok=True)
api_out.mkdir(parents=True, exist_ok=True)

(mobile_out / "openapi.json").write_text(spec.read_text(), encoding="utf-8")
(api_out / "openapi.json").write_text(spec.read_text(), encoding="utf-8")

print("Codegen complete. (placeholder)")
