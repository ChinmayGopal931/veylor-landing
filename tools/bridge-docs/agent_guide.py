import posixpath
import re
from pathlib import Path
from urllib.parse import urlsplit


def on_nav(nav, *, config, files):
    # MkDocs populates these page objects with their source Markdown before post_build.
    global pages
    pages = tuple(nav.pages)


def on_post_build(*, config):
    urls = {page.file.src_uri: page.canonical_url for page in pages}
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
    for page in pages:
        if page.markdown is None:
            page.read_source(config)
        directory = posixpath.dirname(page.file.src_uri)

        def published_link(match):
            target = urlsplit(match.group(1))
            if target.scheme or target.netloc:
                return match.group(0)
            src = posixpath.normpath(posixpath.join(directory, target.path))
            if src not in urls:
                return match.group(0)
            fragment = f"#{target.fragment}" if target.fragment else ""
            return f"]({urls[src]}{fragment})"

        markdown = re.sub(r"\]\(([^\s)]+\.md(?:#[^\s)]*)?)\)", published_link, page.markdown)
        guide.append(markdown.strip())

    (Path(config.site_dir) / "llm.txt").write_text("\n\n".join(guide) + "\n", encoding="utf-8")
