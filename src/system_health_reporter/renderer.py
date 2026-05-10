from pathlib import Path
from datetime import datetime

from jinja2 import Environment, FileSystemLoader

from .models import SystemReport


TEMPLATE_DIR = Path("templates")
REPORT_DIR = Path("reports")

REPORT_DIR.mkdir(exist_ok=True)


def render_report(data: SystemReport) -> Path:

    env = Environment(
        loader=FileSystemLoader(TEMPLATE_DIR)
    )

    template = env.get_template("report.html.j2")

    html_content = template.render(
        generated_at=datetime.now(),
        cpu=data.cpu,
        memory=data.memory,
        disk=data.disk,
        processes=data.processes
    )

    report_file = REPORT_DIR / "system_report.html"

    report_file.write_text(html_content)

    return report_file