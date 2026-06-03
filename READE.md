<!-- READE.md -->
# GitHub Trending CLI

A command-line interface (CLI) application built with Python that fetches and displays trending GitHub repositories using the GitHub REST API.

## Features

* Fetch trending repositories from GitHub
* Filter repositories by duration:

  * Day
  * Week
  * Month
  * Year
* Sort repositories by star count
* Display:

  * Repository Name
  * Description
  * Stars
  * Programming Language
* Limit the number of repositories displayed
* Simple and user-friendly terminal output

---

## Requirements

* Python 3.10+
* requests

---

## Installation

### Clone the Repository

```bash
git clone <repository-url>
cd github-trending-cli
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Usage

### Default Usage

```bash
python main.py
```

This will display the top 10 repositories created in the last week.

### Specify Duration

```bash
python main.py --duration day
```

```bash
python main.py --duration week
```

```bash
python main.py --duration month
```

```bash
python main.py --duration year
```

### Specify Number of Repositories

```bash
python main.py --limit 5
```

### Combine Duration and Limit

```bash
python main.py --duration month --limit 20
```

---

## Example Output

```text
--------------------------------------------------
1. owner/repository

Stars      : 12345
Language   : Python
Description: Example repository description

--------------------------------------------------
2. another/repository

Stars      : 9876
Language   : JavaScript
Description: Another repository description
```

---

## Project Structure

```text
github-trending-cli/
│
├── main.py
├── requirements.txt
├── README.md
└── venv/
```

---

## Technologies Used

* Python
* Requests Library
* GitHub REST API
* Argparse

---

## Future Improvements

* Better output formatting
* Error handling for API failures
* GitHub API rate limit handling
* Colored terminal output
* Export results to JSON or CSV
* Package as a reusable CLI tool

---

## License

This project is open-source and available under the MIT License.
