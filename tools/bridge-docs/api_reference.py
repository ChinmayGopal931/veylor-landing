"""Render the endpoint pages and the shared wire-type reference from OpenAPI."""
import json
import re
import shlex
from textwrap import indent

import yaml
from mkdocs.structure.files import File


ENDPOINTS = "api/endpoints"
TYPES = "../../api-types.md"


def slug(operation):
    return re.sub(r"(?<!^)(?=[A-Z])", "-", operation["operationId"]).lower()


def resolve(spec, item):
    if "$ref" not in item:
        return item
    group, name = item["$ref"].split("/")[-2:]
    definition = spec["components"][group][name]
    merged = {**definition, **item}
    if "properties" in item and "properties" in definition:
        # A false property schema excludes a forward-only field in a reverse response.
        properties = {**definition["properties"], **item["properties"]}
        merged["properties"] = {key: prop for key, prop in properties.items() if prop is not False}
    return merged


def type_label(spec, schema, reference):
    if "$ref" in schema:
        name = schema["$ref"].split("/")[-1]
        link = f"[{name}]({reference}#{name.lower()})"
        definition = spec["components"]["schemas"][name]
        kind = resolve(spec, definition)["type"]
        return f"`{kind}` · {link}"
    for choice in ("oneOf", "anyOf"):
        if choice in schema:
            return " or ".join(type_label(spec, item, reference) for item in schema[choice])
    kind = schema["type"]
    if isinstance(kind, list):
        return " or ".join(f"`{value}`" for value in kind)
    if kind == "array":
        count = schema.get("minItems")
        size = f" (exactly {count})" if count and count == schema.get("maxItems") else ""
        return f"array of {type_label(spec, schema['items'], reference)}{size}"
    return f"`{kind}`"


def table(headers, rows):
    def row(values):
        return "| " + " | ".join(str(v).replace("|", r"\|").replace("\n", " ") for v in values) + " |"

    return "\n".join([row(headers), row(["---"] * len(headers)), *(row(values) for values in rows)])


def fields(spec, schema, reference):
    return table(["Field", "JSON type", "Presence", "Meaning"], [
        (f"`{name}`", type_label(spec, detail, reference),
         "Required" if name in schema.get("required", []) else "*Optional*", detail.get("description", ""))
        for name, detail in schema["properties"].items()
    ])


def expanded_fields(spec, schema):
    """Show the outer object and let readers expand its immediate nested objects."""
    result = []
    for variant in schema.get("oneOf", [schema]):
        obj = resolve(spec, variant)
        result.extend([type_label(spec, variant, TYPES), fields(spec, obj, TYPES)])
        for field, prop in obj["properties"].items():
            nested = resolve(spec, prop)
            if "properties" in nested:
                result.append(f'??? info "Fields of {field}"\n\n' + indent(fields(spec, nested, TYPES), "    "))
    return result


def fence(language, title, body):
    return f'```{language} title="{title}"\n{body}\n```'


def examples(spec, media):
    """Media type examples override schema examples, as required by OpenAPI."""
    if "example" in media:
        return [("", media["example"])]
    if "examples" in media:
        items = []
        for key, item in media["examples"].items():
            example = resolve(spec, item)
            if "value" in example:
                items.append((example.get("summary", key), example["value"]))
        return items
    return [("", value) for value in resolve(spec, media["schema"]).get("examples", [])]


def json_examples(spec, media, title):
    return [
        fence("json", f"{title} · {label}" if label else title, json.dumps(value, indent=2, ensure_ascii=False))
        for label, value in examples(spec, media)
    ]


def curl_example(spec, path, operation, params, body):
    hints = []
    url = spec["servers"][0]["url"].rstrip("/") + path
    headers = []
    for param in params:
        if param["in"] == "path":
            env = re.sub(r"(?<!^)(?=[A-Z])", "_", param["name"]).upper()
            hints.append(f"Set `{env}` to the ID from the maker. {param['description']}")
            url = url.replace("{" + param["name"] + "}", "${" + env + ":?}")
        elif param["in"] == "header":
            hints.append("Set `SWAP_TICKET` to the ticket from acceptance to include it.")
            headers.append(f'-H "{param["name"]}: ${{SWAP_TICKET:-}}"')
    flags = "-isS" if "204" in operation["responses"] else "-sS"
    command = [f'curl {flags} "{url}"', *headers]
    if body:
        command.append("-H 'Content-Type: application/json'")
        if operation["operationId"] in ("quoteForward", "quoteReverse"):
            payload = json.dumps(examples(spec, body)[0][1], indent=2)
            command.append("--data " + shlex.quote(payload))
            hints.append("This example requests a disposable quote. Use your wallet’s own values for a swap you intend to accept.")
        else:
            name = slug(operation) + ".json"
            hints.append(f"Save the request prepared by your wallet as `{name}`.")
            command.append("--data-binary @" + name)
    return [" ".join(hints), fence("bash", "cURL", " \\\n  ".join(command))]


def example_tabs(spec, path, operation, params, body, responses):
    tabs = [("cURL", curl_example(spec, path, operation, params, body))]
    error_examples = []
    for status, response in responses.items():
        media = response.get("content", {}).get("application/json")
        if media:
            samples = json_examples(spec, media, f"HTTP {status}")
            if samples:
                if status.startswith("2"):
                    tabs.append((f"{status} JSON", samples))
                else:
                    error_examples.extend(samples)
        elif status == "204":
            tabs.append(("204 No Content", [response["description"]]))
    if error_examples:
        tabs.append(("Error examples", error_examples))
    return "\n\n".join(
        f'=== "{label}"\n\n' + indent("\n\n".join(block for block in content if block), "    ")
        for label, content in tabs
    )


def endpoint_page(spec, path, method, operation):
    params = [resolve(spec, p) for p in operation.get("parameters", [])]
    body = operation.get("requestBody", {}).get("content", {}).get("application/json")
    responses = {status: resolve(spec, entry) for status, entry in operation["responses"].items()}
    parts = [f"# {operation['summary']}", operation.get("description"),
             fence("text", "Endpoint", f"{method} {path}"), "## Examples",
             example_tabs(spec, path, operation, params, body, responses)]
    if params:
        parts += ["## Request parameters", table(["Name", "In", "Type", "Presence", "Meaning"], [
            (f"`{p['name']}`", p["in"], type_label(spec, p["schema"], TYPES),
             "Required" if p.get("required") else "*Optional*", p["description"]) for p in params
        ])]
    if body:
        parts += ["## Request body", *expanded_fields(spec, body["schema"])]
        if operation["operationId"] not in ("quoteForward", "quoteReverse"):
            parts.extend(json_examples(spec, body, "Request body"))

    parts.append("## Responses")
    errors = []
    error_shapes = {}
    for status, response in responses.items():
        media = response.get("content", {}).get("application/json")
        if status.startswith("2"):
            parts.append(f"### HTTP {status}")
            description = response["description"]
            if description != "Success.":
                parts.append(description)
            if media:
                parts.extend(expanded_fields(spec, media["schema"]))
            continue
        status_label = status if status != "default" else "Other"
        meaning = response["description"]
        for header, detail in response.get("headers", {}).items():
            meaning += f" `{header}` — {detail['description']}"
        formats = []
        for mime in response.get("content", {}):
            if mime == "application/json":
                schema = media["schema"]
                name = schema["$ref"].split("/")[-1]
                error_shapes[name] = spec["components"]["schemas"][name]
                formats.append(f"[{name}]({TYPES}#{name.lower()})")
            else:
                formats.append(f"`{mime}`")
        code_schema = media["schema"].get("properties", {}).get("code", {}) if media else {}
        codes = [code_schema["const"]] if "const" in code_schema else code_schema.get("enum", [])
        errors.append((status_label, " or ".join(formats), ", ".join(f"`{c}`" for c in codes) or "Varies", meaning))
    if errors:
        parts += ["### Errors", table(["HTTP", "Body", "JSON code", "Meaning"], errors)]
        for name, shape in error_shapes.items():
            parts.append(f'??? info "{name} fields"\n\n' + indent(fields(spec, shape, TYPES), "    "))
    return "\n\n".join(part for part in parts if part) + "\n"


def reference_page(spec, introduction):
    parts = [introduction.rstrip()]
    for tag in spec["tags"]:
        rows = []
        for path, methods in spec["paths"].items():
            for method, op in methods.items():
                if op["tags"][0] == tag["name"]:
                    link = f"[{op['summary']}]({ENDPOINTS}/{slug(op)}.md)"
                    rows.append((f"`{method.upper()} {path}`", link))
        parts.extend([f"## {tag['name']}", table(["Endpoint", "Reference"], rows)])

    parts.append("## JSON types")
    for name, schema in spec["components"]["schemas"].items():
        parts.append(f"### {name}")
        if schema.get("description"):
            parts.append(schema["description"])
        if "properties" in schema:
            parts.append(fields(spec, schema, "api-types.md"))
        elif "enum" in schema:
            parts.append("Allowed values are " + ", ".join(f"`{v}`" for v in schema["enum"]) + ".")
        elif "minimum" in schema:
            parts.append(f"JSON {schema['type']} from {schema['minimum']} to {schema['maximum']}.")
        else:
            parts.append(f"Encoded as {type_label(spec, schema, 'api-types.md')}.")
    return "\n\n".join(parts) + "\n"


def on_files(files, *, config):
    spec = yaml.safe_load(files.get_file_from_path("openapi.yaml").content_string)
    groups = {tag["name"]: [] for tag in spec["tags"]}
    for path, methods in spec["paths"].items():
        for verb, operation in methods.items():
            method = verb.upper()
            uri = f"{ENDPOINTS}/{slug(operation)}.md"
            groups[operation["tags"][0]].append({f"{method} {operation['summary']}": uri})
            content = endpoint_page(spec, path, method, operation)
            files.append(File.generated(config, uri, content=content))

    # Build from the authored list each time, including during a live-reload build.
    section = next(section for section in config.nav if "Bridge API" in section)
    navigation = []
    for entry in config.extra["bridge_api_navigation"]:
        if entry == "endpoints":
            navigation.extend({name: pages} for name, pages in groups.items())
        else:
            navigation.append(entry)
    section["Bridge API"] = navigation
    reference = files.get_file_from_path("api-types.md")
    reference.content_string = reference_page(spec, reference.content_string)
    return files
