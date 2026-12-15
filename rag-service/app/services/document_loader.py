from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]
PORTFOLIO_FILE = BASE_DIR / "data" / "portfolio.md"


def load_portfolio_document() -> str:
    """
    Load portfolio information from the Markdown file.
    """

    if not PORTFOLIO_FILE.exists():
        raise FileNotFoundError(
            f"Portfolio document not found: {PORTFOLIO_FILE}"
        )

    content = PORTFOLIO_FILE.read_text(encoding="utf-8")

    if not content.strip():
        raise ValueError("Portfolio document is empty.")

    return content
