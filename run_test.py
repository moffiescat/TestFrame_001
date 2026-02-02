import os
import pytest

if __name__ == "__main__":
    test_case_dir = "./testcases"
    report_dir = "./reports"
    if not os.path.exists(report_dir):
        os.makedirs(report_dir)

    pytest_args = [
        test_case_dir,
        "-v",
        "--html=" + os.path.join(report_dir,"test_report.html"),
        "--self-contained-html",
        "-s"
    ]

pytest.main(pytest_args)
