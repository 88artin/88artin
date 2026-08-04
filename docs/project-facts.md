# Project facts

Last verified: 2026-08-04

This page separates facts checked from repository content and local validation
from items that should not be implied by the portfolio.

## CSV Data Cleaner Pro

### Verified

- Purpose: load, inspect, clean, and export CSV files.
- Implemented cleaning: surrounding whitespace removal and exact duplicate-row
  removal.
- Reporting: row and column summary, column names, and total missing-cell count.
- Interfaces: a pandas-based command-line workflow and a PySide6 desktop GUI on
  the current `main` branch.
- Tests: 6 `unittest` tests were discovered and passed locally on 2026-08-04.
- Compile check: 4 Python files compiled in memory without syntax errors.
- Repository: <https://github.com/88artin/csv-data-cleaner-pro>
- Git tag and public source release: `v0.2.0`.
- A local PyInstaller Windows executable exists and was launched successfully
  to its main window for the portfolio screenshot.

### Qualification

- The `v0.2.0` tag points to a commit before the GUI was added.
- The public `v0.2.0` release contains source archives only; it has no attached
  executable.
- The local executable launch was checked, but an end-to-end file
  load/clean/export workflow was not run through that executable.
- The local executable was not used as the basis for a public download claim.

### Missing

- A repository license file.
- A GitHub Actions workflow.
- A screenshot in the project repository.

## InvoiceDesk Pro

### Verified

- Purpose: offline customer, product/service, and invoice management.
- Implemented workflows include multi-item invoices, input validation, search,
  discounts, tax, invoice statuses, SQLite storage, PDF/CSV export, and backup
  and restore.
- Money calculations use `Decimal` with `ROUND_HALF_UP`.
- Tests: 37 isolated `unittest` tests were discovered and passed locally on
  2026-08-04.
- Compile check: 32 Python files compiled in memory without syntax errors.
- A GitHub Actions workflow runs compilation and tests on Windows with
  Python 3.12.
- The repository includes an MIT License and a PyInstaller spec.
- Repository: <https://github.com/88artin/invoice-desk-pro>
- Published release: [v1.0.0](https://github.com/88artin/invoice-desk-pro/releases/tag/v1.0.0).
- The release contains `InvoiceDeskPro.exe`; its published byte size matches the
  local build checked on 2026-08-04.
- The copied dashboard screenshot is a real application screenshot using
  demonstration data.

### Qualification

- The application is designed for one local operator.
- Local data is not encrypted at rest.
- Complex-script PDF output requires an appropriate embedded font.
- Tax and invoice requirements must be reviewed for the user's jurisdiction.
- The InvoiceDesk Windows executable was found and size-matched to the release
  asset, but was not launched during this portfolio build.

## Not verified or not claimed

- Client count, revenue, downloads, stars, testimonials, or market adoption.
- Performance at a particular file size or number of records.
- Compliance with a particular country's accounting or tax rules.
- Code-signing or antivirus reputation for either executable.
- Commercial client history.
