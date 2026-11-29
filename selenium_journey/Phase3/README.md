# Phase 3 — Modular and Reliable Selenium Web Scraper

## Overview

Phase 3 of my Python Selenium web-scraping journey focuses on transforming a basic web scraper into a modular, maintainable, and more reliable application.

The scraper extracts book information from [Books to Scrape](https://books.toscrape.com/), validates records, handles runtime exceptions, exports structured data, and maintains persistent execution logs.

The primary objective is to learn professional software engineering practices alongside web scraping.

## Project Structure

```text
Phase3/
├── modular_book_scraper.py
├── logging_practice.py
├── csv_books.csv
├── json_books.json
├── scraper.log
└── README.md
```

CSV, JSON, and log files are generated during execution.

## Key Features

- Modular and reusable functions.
- Automated multi-page scraping.
- CSS selectors and explicit waits.
- Book title, price, and availability extraction.
- Data validation and invalid-record tracking.
- Missing-element exception handling.
- Stale-element recovery with a maximum of three attempts.
- CSV and JSON data exports.
- Page-level checkpointing.
- Emergency data saving during timeout exceptions.
- Defensive browser initialization.
- Safe browser resource cleanup.
- Professional logging with timestamps and severity levels.
- Contextual error and retry messages.

## Learning Journey

### Day 1 — Modular Programming

- Refactored the scraper into reusable functions.
- Separated extraction, validation, and pagination responsibilities.
- Implemented multi-page scraping.
- Tracked valid and invalid records.
- Improved code readability and maintainability.

### Day 2 — Exception Handling and Retry Mechanisms

- Understood runtime exceptions in Selenium.
- Implemented book-level exception handling.
- Handled missing required elements.
- Implemented stale-element retries.
- Re-located elements before retrying extraction.
- Used Python's `for-else` control flow.
- Prevented repeated extraction after successful attempts.

### Day 3 — Data Persistence and Recovery

- Implemented reusable CSV and JSON export functions.
- Understood write mode versus append mode.
- Implemented page-level checkpointing.
- Preserved collected records during timeout exceptions.
- Introduced fault injection to test timeout recovery.
- Successfully tested normal execution and simulated timeout recovery.

### Day 4 — Professional Logging and Defensive Programming

- Learned Python's built-in `logging` module.
- Understood five logging severity levels.
- Configured logging thresholds.
- Implemented persistent file-based logging.
- Added timestamps and custom log formatting.
- Used append mode to preserve execution history.
- Implemented application lifecycle logging.
- Added contextual extraction and retry messages.
- Replaced print statements with logging methods.
- Understood Selenium exception inheritance and handler ordering.
- Implemented defensive browser initialization and conditional cleanup.
- Explored multiple logging handlers.

## Modular Architecture

| Function | Responsibility |
|----------|----------------|
| `extract_book_data()` | Extracts individual book information |
| `validate_book_data()` | Validates required book fields |
| `go_to_next_page()` | Handles page navigation |
| `save_to_csv()` | Exports collected records to CSV |
| `save_to_json()` | Exports collected records to JSON |

## Application Workflow

```mermaid
flowchart TD
    A[Start scraping job] --> B[Configure logging and initialize browser]
    B --> C[Load target website]
    C --> D[Locate book elements]
    D --> E[Extract book information]
    E --> F{Valid record?}
    F -->|Yes| G[Store record]
    F -->|No| H[Track invalid record]
    G --> I{More books on page?}
    H --> I
    I -->|Yes| E
    I -->|No| J[Save CSV and JSON checkpoint]
    J --> K{Page limit reached or no next page?}
    K -->|No| L[Navigate to next page]
    L --> D
    K -->|Yes| M[Log execution summary]
    M --> N[Release browser resources]
```

The workflow represents normal execution. Exceptions are handled separately.

## Exception Handling

| Exception | Handling strategy |
|---|---|
| `NoSuchElementException` | Log the failure and skip the affected book |
| `StaleElementReferenceException` | Re-locate book elements and retry extraction |
| `TimeoutException` | Log the timeout and save collected records |
| `WebDriverException` | Log browser or WebDriver failure |

Specific exception handlers are placed before general exception handlers.

Browser initialization occurs inside the `try` block, and browser cleanup is handled through `finally` with a conditional driver check.

## Data Persistence and Checkpointing

Collected records are exported after every completed page.

| Checkpoint | Cumulative records |
|---|---:|
| Page 1 | 20 |
| Page 2 | 40 |
| Page 3 | 60 |

Both export functions use write mode because the complete collection of valid records is maintained in memory.

This prevents repeated checkpoint saves from appending the same records multiple times.

If a timeout occurs, the scraper attempts to preserve collected records through emergency CSV and JSON exports.

## Professional Logging

The scraper uses Python's built-in logging module to maintain an execution history.

### Logging Levels

| Level | Purpose |
|---|---|
| DEBUG | Detailed extraction and attempt information |
| INFO | Normal application activities and summaries |
| WARNING | Invalid data and potentially recoverable failures |
| ERROR | Failed extraction operations and timeouts |
| CRITICAL | Severe WebDriver failures |

### Logging Configuration

- Minimum severity: INFO
- Log file: `scraper.log`
- File mode: append
- Encoding: UTF-8
- Date format: YYYY-MM-DD HH:MM:SS
- Message format: timestamp, severity, and message

### Example Log Output

```text
2026-11-29 10:42:20 | INFO | Scraping job started.
2026-11-29 10:42:22 | INFO | Chrome browser initialized successfully.
2026-11-29 10:42:26 | INFO | Target website loaded successfully.
2026-11-29 10:42:34 | INFO | Scraping job done successfully.
2026-11-29 10:42:34 | INFO | Valid records: 60
2026-11-29 10:42:34 | INFO | Invalid_records: 0
```

Logging improves application observability, debugging, and failure investigation.

## Testing and Results

### Test 1 — Normal Execution

| Metric | Result |
|---|---:|
| Pages processed | 3 |
| Valid records | 60 |
| Invalid records | 0 |
| Total collected records | 60 |
| Checkpoint export operations | 6 |

**Result: Passed**

### Test 2 — Simulated Timeout Recovery

A timeout exception was deliberately introduced after processing the second page to evaluate data recovery.

| Metric | Result |
|---|---|
| Pages completed | 2 |
| Records collected | 40 |
| Timeout handler executed | Yes |
| Emergency CSV export reported | Successful |
| Emergency JSON export reported | Successful |

**Result: Passed**

### Test 3 — Professional Logging

| Test | Result |
|---|---|
| Application lifecycle logging | Passed |
| Persistent log storage | Passed |
| Timestamp formatting | Passed |
| Append-mode logging | Passed |
| Normal execution summary | Passed |
| Final record count | 60 |

**Result: Passed**

Additional exception-path testing and independent output-file verification are planned.

## Technologies Used

- Python
- Selenium WebDriver
- Google Chrome
- Python CSV module
- Python JSON module
- Python Logging module
- Git and GitHub
- Visual Studio Code

## Installation and Usage

### Prerequisites

- Python 3
- Google Chrome
- Selenium

Install Selenium:

```bash
python -m pip install selenium
```

Navigate to the Phase3 directory and execute:

```bash
python modular_book_scraper.py
```

The scraper generates the following files in the current working directory:

- `csv_books.csv`
- `json_books.json`
- `scraper.log`

CSV and JSON files are updated during checkpointing, while new log messages are appended to the existing log file.

## Engineering Concepts Learned

- Modular programming
- Separation of concerns
- Defensive programming
- Exception inheritance
- Exception handler ordering
- Retry mechanisms
- Data validation
- Data persistence
- Checkpointing
- Fault injection
- Functional testing
- Application observability
- Resource management
- Software reliability and maintainability

## Future Improvements

- Simultaneous terminal and file logging.
- Log rotation and retention policies.
- Atomic file writing.
- Duplicate record detection.
- Stable identifier-based element recovery.
- Automated unit and integration testing.
- Additional exception recovery tests.
- Database integration.
- Configurable scraping parameters.

## Project Status

**Phase 3 — Core implementation completed.**

The scraper successfully processes multiple pages, validates records, exports structured data, preserves collected records during tested timeout scenarios, and maintains persistent execution logs.

Further reliability testing and production-oriented improvements remain planned.

---

*Part of my Python Practical Journey toward becoming an industry-ready software engineer.*