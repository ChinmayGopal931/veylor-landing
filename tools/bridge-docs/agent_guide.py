from pathlib import Path


# Order the standalone guide for a reader who has never seen the bridge.
CHAPTERS = ("index", "protocol", "quickstart", "api")


def on_post_build(*, config):
    chapters = []
    for slug in CHAPTERS:
        markdown = (Path(config.docs_dir) / f"{slug}.md").read_text()
        for target in CHAPTERS:
            route = "" if target == "index" else target + "/"
            markdown = markdown.replace(f"]({target}.md)", f"]({config.site_url}{route})")
        chapters.append(markdown.strip())

    guide = "\n\n---\n\n".join(chapters) + "\n"
    for filename in ("llms.txt", "llm.txt"):
        (Path(config.site_dir) / filename).write_text(guide)
