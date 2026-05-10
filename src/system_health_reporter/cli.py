from pathlib import Path

from .collector import collect_system_data
from .renderer import render_report
from .logger import setup_logger


logger = setup_logger()


def main() -> None:

    logger.info("System Health Reporter Started")

    try:
        data = collect_system_data()

        report_path = render_report(data)

        logger.info("Report generated successfully")

        print(f"Report generated: {report_path}")

    except Exception as error:

        logger.exception("Application failed")

        print(f"Application failed: {error}")