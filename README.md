# Workshop Web Scraping SMK

This project is a web scraping workshop that demonstrates how to extract data from websites using Python libraries.

## Requirements

- Python 3.x
- pip (Python package installer)

## Installation

1. Create and activate a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install required libraries:
```bash
pip install -r requirements.txt
```

## Dependencies

The project uses the following main libraries:
- `beautifulsoup4`: For parsing HTML and extracting data
- `requests`: For making HTTP requests
- `pandas`: For data manipulation and export
- `fake-useragent`: For rotating user agents
- `lxml`: For fast HTML parsing

## Usage

1. Make sure you have activated your virtual environment
2. Run the scraping script:
```bash
python main.py
```

## Important Notes

- Always respect the website's robots.txt and terms of service
- Include appropriate delays between requests to avoid overwhelming the target server
- Some websites may have anti-scraping measures in place

## License

This project is for educational purposes only.
