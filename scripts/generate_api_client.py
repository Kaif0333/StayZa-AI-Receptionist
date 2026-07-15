from __future__ import annotations

import argparse
import json
import re
from collections.abc import Mapping
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
OPENAPI_PATH = ROOT / "docs" / "api" / "openapi.json"
ERROR_CATALOG_PATH = ROOT / "machine" / "api-error-catalog.yaml"
PERMISSION_CATALOG_PATH = ROOT / "machine" / "roles-permissions.yaml"
OUTPUT_PATH = ROOT / "packages" / "api-client" / "src" / "contracts.generated.ts"
HTTP_METHODS = ("get", "post", "put", "patch", "delete")


def _quoted(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def _reference_name(reference: str) -> str:
    prefix = "#/components/schemas/"
    if not reference.startswith(prefix):
        raise ValueError(f"Unsupported OpenAPI reference: {reference}")
    return reference.removeprefix(prefix)


def _ts_type(raw_schema: object) -> str:
    if not isinstance(raw_schema, Mapping):
        return "unknown"
    schema: Mapping[str, Any] = raw_schema
    if "$ref" in schema:
        return _reference_name(str(schema["$ref"]))
    if "const" in schema:
        return _quoted(schema["const"])
    if "enum" in schema:
        values = schema["enum"]
        if isinstance(values, list) and values:
            return " | ".join(_quoted(value) for value in values)
    for combinator, separator in (("anyOf", " | "), ("oneOf", " | "), ("allOf", " & ")):
        alternatives = schema.get(combinator)
        if isinstance(alternatives, list) and alternatives:
            return separator.join(f"({_ts_type(item)})" for item in alternatives)

    raw_type = schema.get("type")
    if isinstance(raw_type, list):
        return " | ".join(_ts_type({**schema, "type": item}) for item in raw_type)
    if raw_type == "string":
        result = "string"
    elif raw_type in {"integer", "number"}:
        result = "number"
    elif raw_type == "boolean":
        result = "boolean"
    elif raw_type == "null":
        result = "null"
    elif raw_type == "array":
        result = f"Array<{_ts_type(schema.get('items', {}))}>"
    elif raw_type == "object" or "properties" in schema:
        properties = schema.get("properties", {})
        required = set(schema.get("required", []))
        fields: list[str] = []
        if isinstance(properties, Mapping):
            for name, property_schema in properties.items():
                optional = "" if name in required else "?"
                fields.append(f"{_quoted(name)}{optional}: {_ts_type(property_schema)};")
        shape = "{ " + " ".join(fields) + " }" if fields else "Record<string, never>"
        additional = schema.get("additionalProperties")
        if additional is True:
            shape = f"{shape} & Record<string, unknown>" if fields else "Record<string, unknown>"
        elif isinstance(additional, Mapping):
            additional_type = _ts_type(additional)
            shape = (
                f"{shape} & Record<string, {additional_type}>"
                if fields
                else f"Record<string, {additional_type}>"
            )
        result = shape
    else:
        result = "unknown"
    return f"{result} | null" if schema.get("nullable") is True else result


def _parameters_type(operation: Mapping[str, Any], location: str) -> str:
    fields: list[str] = []
    for parameter in operation.get("parameters", []):
        if not isinstance(parameter, Mapping) or parameter.get("in") != location:
            continue
        name = str(parameter["name"])
        if location == "header" and name.lower() in {
            "x-csrf-token",
            "x-request-id",
            "x-trace-id",
        }:
            continue
        optional = "" if parameter.get("required") is True else "?"
        fields.append(f"{_quoted(name)}{optional}: {_ts_type(parameter.get('schema', {}))};")
    return "{ " + " ".join(fields) + " }" if fields else "NoParameters"


def _request_type(operation: Mapping[str, Any]) -> str:
    request_body = operation.get("requestBody")
    if not isinstance(request_body, Mapping):
        return "undefined"
    content = request_body.get("content", {})
    if not isinstance(content, Mapping):
        return "undefined"
    media = content.get("application/json")
    if not isinstance(media, Mapping):
        return "undefined"
    result = _ts_type(media.get("schema", {}))
    return result if request_body.get("required") is True else f"{result} | undefined"


def _response_type(operation: Mapping[str, Any]) -> str:
    responses = operation.get("responses", {})
    if not isinstance(responses, Mapping):
        return "undefined"
    success_codes = sorted(
        str(code) for code in responses if re.fullmatch(r"2\d\d", str(code)) is not None
    )
    if not success_codes:
        raise ValueError(f"Operation {operation.get('operationId')} has no successful response")
    response = responses[success_codes[0]]
    if not isinstance(response, Mapping):
        return "undefined"
    content = response.get("content", {})
    if not isinstance(content, Mapping):
        return "undefined"
    media = content.get("application/json")
    return _ts_type(media.get("schema", {})) if isinstance(media, Mapping) else "undefined"


def _operation_rows(schema: Mapping[str, Any]) -> list[tuple[str, str, str, Mapping[str, Any]]]:
    rows: list[tuple[str, str, str, Mapping[str, Any]]] = []
    paths = schema.get("paths", {})
    if not isinstance(paths, Mapping):
        raise ValueError("OpenAPI paths must be an object")
    for path, path_item in sorted(paths.items()):
        if not isinstance(path_item, Mapping):
            continue
        for method in HTTP_METHODS:
            operation = path_item.get(method)
            if not isinstance(operation, Mapping):
                continue
            operation_id = operation.get("operationId")
            if not isinstance(operation_id, str):
                raise ValueError(f"{method.upper()} {path} has no operationId")
            rows.append((operation_id, method.upper(), str(path), operation))
    operation_ids = [row[0] for row in rows]
    if len(operation_ids) != len(set(operation_ids)):
        raise ValueError("OpenAPI operation IDs must be unique")
    return sorted(rows)


def generated_contracts() -> str:
    schema = json.loads(OPENAPI_PATH.read_text(encoding="utf-8"))
    error_catalog = yaml.safe_load(ERROR_CATALOG_PATH.read_text(encoding="utf-8"))
    permission_catalog = yaml.safe_load(PERMISSION_CATALOG_PATH.read_text(encoding="utf-8"))
    errors = sorted(error_catalog["errors"], key=lambda item: item["code"])
    permissions = sorted(permission_catalog["permissions"])
    rows = _operation_rows(schema)
    components = schema.get("components", {}).get("schemas", {})

    lines = [
        "// Generated by scripts/generate_api_client.py. Do not edit by hand.",
        "",
        "export type NoParameters = Record<never, never>;",
        "",
    ]
    for name, component in sorted(components.items()):
        lines.append(f"export type {name} = {_ts_type(component)};")
    lines.extend(
        [
            "",
            "export const permissionCodes = " + _quoted(permissions) + " as const;",
        ]
    )
    if "PermissionCode" not in components:
        lines.append("export type PermissionCode = (typeof permissionCodes)[number];")
    lines.extend(["", "export const apiErrorCatalog = {"])
    for item in errors:
        lines.append(
            f"  {_quoted(item['code'])}: "
            + _quoted(
                {
                    "http": item["http"],
                    "retryable": item["retryable"],
                    "message": item["message"],
                    "implementationStatus": item["implementation_status"],
                }
            )
            + ","
        )
    lines.extend(
        [
            "} as const;",
            "export type ApiErrorCode = keyof typeof apiErrorCatalog;",
            "",
            "export interface ApiOperations {",
        ]
    )
    for operation_id, method, path, operation in rows:
        lines.extend(
            [
                f"  {_quoted(operation_id)}: {{",
                f"    method: {_quoted(method)};",
                f"    path: {_quoted(path)};",
                f"    pathParams: {_parameters_type(operation, 'path')};",
                f"    queryParams: {_parameters_type(operation, 'query')};",
                f"    headerParams: {_parameters_type(operation, 'header')};",
                f"    body: {_request_type(operation)};",
                f"    response: {_response_type(operation)};",
                "  };",
            ]
        )
    lines.extend(["}", "", "export const operationDefinitions = {"])
    for operation_id, method, path, operation in rows:
        error_codes = operation.get("x-stayza-error-codes", [])
        lines.append(
            f"  {_quoted(operation_id)}: {{ method: {_quoted(method)}, path: {_quoted(path)}, "
            f"errorCodes: {_quoted(error_codes)} }},"
        )
    lines.extend(
        [
            "} as const satisfies Record<keyof ApiOperations, {",
            "  method: string;",
            "  path: string;",
            "  errorCodes: readonly ApiErrorCode[];",
            "}>;",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate or verify the typed StayZa API contract")
    parser.add_argument("--write", action="store_true", help="write the generated TypeScript")
    arguments = parser.parse_args()
    expected = generated_contracts()
    if arguments.write:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(expected, encoding="utf-8", newline="\n")
        print(f"Wrote {OUTPUT_PATH.relative_to(ROOT).as_posix()}")
        return 0
    if not OUTPUT_PATH.is_file() or OUTPUT_PATH.read_text(encoding="utf-8") != expected:
        print("Generated API client contracts are missing or stale; run `pnpm openapi:generate`.")
        return 1
    print("Generated API client contracts are current.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
