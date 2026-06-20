# Customer Review Sentiment Analyzer

    A beginner-friendly but professional Python product for small businesses.

    ## Business problem solved

    Owners receive reviews but struggle to identify recurring customer complaints.

    ## Target customers

    Restaurants, hotels, local services, online shops, and agencies.

    ## Features

    - Validated business records with clear error messages
    - Domain calculations and management KPIs
    - Automatic business alerts
    - CSV, Excel, HTML, and PDF exports
    - Generated dashboard screenshot
    - JSON persistence with atomic writes
    - Automated tests and realistic sample data
    - Fields included: Review Id, Source, Rating, Text, Sentiment Score, Responded

    ## Technology stack

    - Python 3.10+
    - openpyxl for Excel reports
    - ReportLab for PDF reports
    - Pillow for screenshot generation
    - unittest for automated testing

    ## Architecture

    ```text
    src/review_analyzer/
    |-- config.py      # Business schema, calculations, samples, and KPI rules
    |-- storage.py     # Safe JSON persistence
    |-- service.py     # Validation, calculations, KPIs, and alerts
    |-- reports.py     # CSV, Excel, HTML, PDF, and screenshot exports
    |-- features.py    # Project-specific extension
    `-- cli.py         # Command-line interface
    ```

    The configuration layer contains business rules, the service layer performs
    calculations, and reporting is isolated from storage. This makes client
    customizations safer and easier to test.

    ## Installation

    ```bash
    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    pip install -e .
    ```

    ## Usage

    ```bash
    python -m review_analyzer.cli demo
    python -m review_analyzer.cli summary
    python -m review_analyzer.cli alerts
    python -m review_analyzer.cli export
    ```

    Reports are written to `output/`. The sample dashboard is written to
    `screenshots/preview.png`.

    ## Screenshots

    ![Dashboard preview](screenshots/preview.png)

    ## Testing

    ```bash
    python -m unittest discover -s tests -v
    ```

    ## What to understand before selling

    - Confirm the client's required fields, currency, tax rules, and workflow.
    - Never use real private business data in a public repository.
    - Payroll, accounting, HR, and contract tools support decisions but do not
      replace certified legal, tax, or payroll advice.
    - Price customizations based on integrations, UI requirements, and ongoing
      support—not only the number of code files.
    - Demonstrate the sample workflow before promising a delivery date.

    ## Future improvements

    - German sentiment vocabulary
- Topic clustering
- Review API import
- Suggested responses

    ## Freelance service

    See [SALES.md](SALES.md) for a ready Fiverr/Upwork offer and price packages.

    ## Author

    Ayoub Tayari - Computer Engineering student at RWTH Aachen University
