import posixpath
import re
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urlunsplit


def on_nav(nav, *, config, files):
    global pages, published_files
    pages = tuple(nav.pages)
    published_files = {file.src_uri: urljoin(config.site_url, file.url) for file in files}


# Keep fenced and inline examples verbatim when expanding links for use outside the site.
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
MATERIAL_GROUP = re.compile(r'(?:===|\?\?\?\+? [\w-]+) "([^"]+)"\s*')
LINK = re.compile(
    r"(?P<code>(?P<ticks>`+).*?(?P=ticks))"
    r"|(?P<prefix>\]\(\s*|^ {0,3}\[[^\]]+\]:\s*)"
    r"(?:<(?P<angle>[^>\n]+)>|(?P<url>[^\s)]+))"
)


def portable_markdown(page):
    directory = posixpath.dirname(page.file.src_uri)

    def expand(match):
        if match.group("code"):
            return match[0]
        target = match.group("angle") or match.group("url")
        parts = urlsplit(target)
        if parts.scheme or parts.netloc:
            return match[0]
        src = posixpath.normpath(posixpath.join(directory, parts.path))
        published = published_files.get(src) if parts.path else None
        url = urljoin(page.canonical_url, target)
        if published:
            url = urlunsplit((*urlsplit(published)[:3], parts.query, parts.fragment))
        return match["prefix"] + (f"<{url}>" if match["angle"] else url)

    lines = []
    fence = ""
    group_depth = 0
    for line in page.markdown.splitlines():
        # Material indents each tab or disclosure body four spaces. Flatten those
        # wrappers so a standalone Markdown reader renders their tables and examples.
        if not fence and line.strip():
            indentation = len(line) - len(line.lstrip(" "))
            group_depth = min(group_depth, indentation // 4)
        line = line[group_depth * 4:]
        group = MATERIAL_GROUP.fullmatch(line)
        if not fence and group:
            lines.append(f"**{group[1]}**")
            group_depth += 1
            continue
        marker = FENCE.match(line)
        if marker and not fence:
            fence = marker[1]
        elif fence:
            if marker and marker[1].startswith(fence) and not line[marker.end():].strip():
                fence = ""
        else:
            line = LINK.sub(expand, line)
        lines.append(line)
    return "\n".join(lines).strip() + "\n"


def markdown_uri(page):
    return f"markdown/{page.file.src_uri}"


def on_page_context(context, *, page, config, nav):
    # All Markdown hooks have run, including the OpenAPI reference generator.
    uri = markdown_uri(page)
    output = Path(config.site_dir) / uri
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(portable_markdown(page), encoding="utf-8")
    context["page_markdown_uri"] = uri
    return context


def on_post_build(*, config):
    site = Path(config.site_dir)
    guide = [
        "# Veylor documentation for agents",
        "Veylor is a self-custodial wallet for shielded ZEC and shielded USDC. "
        "Its atomic bridge keeps ZEC shielded and settles USDC in public escrow on Ethereum. "
        "Use https://api-testnet.veylor.cash for public API integrations. "
        "The wallet runs a capped mainnet beta. The public mainnet API is coming soon.",
        "## Contents\n\n" + "\n".join(
            f"- [{page.title}]({page.canonical_url})" for page in pages
        ),
    ]
    guide.extend((site / markdown_uri(page)).read_text(encoding="utf-8").rstrip() for page in pages)
    (site / "llm.txt").write_text("\n\n".join(guide) + "\n", encoding="utf-8")
