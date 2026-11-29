from pathlib import Path

import yaml


def schema_link(name):
    return f"[{name}](api-types.md#{name.lower()})"


def wire_type(schema):
    if "$ref" in schema:
        return schema_link(schema["$ref"].split("/")[-1])
    for alternatives in ("oneOf", "anyOf"):
        if alternatives in schema:
            return " or ".join(wire_type(item) for item in schema[alternatives])
    kind = schema["type"]
    if isinstance(kind, list):
        return " or ".join(f"`{value}`" for value in kind)
    if kind == "array":
        count = schema.get("minItems")
        suffix = f" (exactly {count})" if count and count == schema.get("maxItems") else ""
        return f"array of {wire_type(schema['items'])}{suffix}"
    return f"`{kind}`"


def on_page_markdown(markdown, *, page, config, files):
    if page.file.src_uri != "api-types.md":
        return markdown
    spec = yaml.safe_load((Path(config.docs_dir) / "openapi.yaml").read_text(encoding="utf-8"))
    components = spec["components"]
    parts = [markdown.rstrip()]
    for tag in spec["tags"]:
        rows = ["| Method and path | Arguments | Success |", "| --- | --- | --- |"]
        for path, methods in spec["paths"].items():
            for method, op in methods.items():
                if tag["name"] not in op["tags"]:
                    continue
                args = []
                for ref in op.get("parameters", []):
                    param = components["parameters"][ref["$ref"].split("/")[-1]]
                    presence = "required" if param.get("required", False) else "optional"
                    args.append(f"{param['in'].title()} `{param['name']}` ({presence})")
                if "requestBody" in op:
                    body = op["requestBody"]["content"]["application/json"]["schema"]
                    args.append("JSON " + wire_type(body))
                success = op["responses"].get("200")
                result = "204, empty body" if success is None else "200 " + wire_type(success["content"]["application/json"]["schema"])
                rows.append(f"| `{method.upper()} {path}`<br>{op['summary']} | {'<br>'.join(args) or 'None'} | {result} |")
        parts.extend([f"## {tag['name']}", "\n".join(rows)])

    parts.append("## JSON types")
    for name, schema in components["schemas"].items():
        parts.append(f"### {name}")
        if schema.get("description"):
            parts.append(schema["description"])
        if "properties" in schema:
            rows = ["| Field | JSON type | Required | Meaning |", "| --- | --- | --- | --- |"]
            for field, detail in schema["properties"].items():
                required = "Yes" if field in schema.get("required", []) else "No"
                rows.append(f"| `{field}` | {wire_type(detail)} | {required} | {detail.get('description', '')} |")
            parts.append("\n".join(rows))
        elif "enum" in schema:
            parts.append("Allowed values are " + ", ".join(f"`{v}`" for v in schema["enum"]) + ".")
        elif "minimum" in schema:
            parts.append(f"JSON {schema['type']} from {schema['minimum']} to {schema['maximum']}.")
        else:
            parts.append(f"Encoded as {wire_type(schema)}.")
    return "\n\n".join(parts) + "\n"
