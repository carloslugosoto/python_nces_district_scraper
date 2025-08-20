# Python Web Scraper for NCES School District Data

## Objective
This project is a demonstration of a robust, two-stage web scraping solution built with Python. Its goal is to extract foundational data for US school districts directly from the official NCES (National Center for Education Statistics) government database.

## Key Features
- **Two-Stage Scraping:** The script first performs a search to gather a list of unique detail page URLs and then visits each URL to perform a precise data extraction.
- **Resilient Selectors:** Utilizes a combination of CSS Class and precise XPath selectors to reliably locate data, even within complex HTML structures.
- **Dynamic Content Handling:** Built with Selenium to automate browser actions, handle JavaScript-driven search forms, and manage page load waits.
- **Clean Data Output:** Processes and structures the extracted information into a clean, ready-to-use CSV file using the Pandas library.

## Technologies Used
- **Language:** Python
- **Libraries:**
  - `selenium`: For browser automation and dynamic content scraping.
  - `pandas`: For data structuring and CSV export.
  - `webdriver-manager`: For automatic management of the Chrome WebDriver.

## How to Run
1.  Clone the repository:
    ```bash
    git clone https://github.com/TU_USUARIO/NOMBRE_DEL_REPO.git
    ```
2.  Navigate to the project directory:
    ```bash
    cd NOMBRE_DEL_REPO
    ```
3.  Create and activate a virtual environment:
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # On Windows: .\.venv\Scripts\activate
    ```
4.  Install the required dependencies:
    ```bash
    pip install -r requirements.txt
    ```
5.  Run the script:
    ```bash
    python generate_demo_list.py
    ```
6.  The output will be saved as `demo_districts_sample.csv`.