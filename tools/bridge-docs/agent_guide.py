from pathlib import Path


# Order the standalone guide for a reader who has never seen the bridge.
CHAPTERS = ("index", "protocol", "quickstart", "api")


def on_post_build(*, config):
    chapters = []
    for slug in CHAPTERS:
        markdown = (Path(config.docs_dir) / f"{slug}.md").read_text()
        for target in CHAPTERS:
            route = "" if target == "index" else target + "/"
            url = f"{config.site_url}{route}"
            markdown = markdown.replace(f"]({target}.md)", f"]({url})")
            markdown = markdown.replace(f"]({target}.md#", f"]({url}#")
        chapters.append(markdown.strip())

    guide = "\n\n---\n\n".join(chapters) + "\n"
    (Path(config.site_dir) / "llm.txt").write_text(guide)
