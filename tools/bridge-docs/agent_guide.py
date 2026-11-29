from pathlib import Path


def on_post_build(*, config):
    source = Path(config.docs_dir) / "index.md"
    (Path(config.site_dir) / "llms.txt").write_bytes(source.read_bytes())
