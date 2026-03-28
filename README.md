\#  End-to-End ETL Pipeline: API Extraction \& Web Scraping



\##  Overview



This project demonstrates an end-to-end \*\*ETL (Extract, Transform, Load) pipeline\*\* built using Python. It integrates \*\*API data extraction\*\* and \*\*web scraping\*\*, followed by data cleaning, transformation, and storage of both raw and processed datasets.



The goal of this project is to simulate a real-world data engineering workflow, where data is collected from multiple sources, standardized, and prepared for downstream analytics.



\---



\##  Pipeline Architecture



The pipeline follows a standard ETL design:



\*\*Extract → Transform → Load\*\*



1\. \*\*Extract\*\*



&#x20;  \* Fetch structured user data from an API

&#x20;  \* Scrape unstructured book data from a website



2\. \*\*Transform\*\*



&#x20;  \* Clean and standardize datasets

&#x20;  \* Handle missing values

&#x20;  \* Convert data types

&#x20;  \* Perform feature normalization



3\. \*\*Load\*\*



&#x20;  \* Store raw datasets for traceability

&#x20;  \* Store cleaned datasets for analysis



\---



\## 🔗 Data Sources



\### 1. API Data



\* Source: JSONPlaceholder API

\* Endpoint: https://jsonplaceholder.typicode.com/users

\* Data Type: JSON



Fields extracted:



\* Name

\* Username

\* Email

\* City (nested field)

\* Company (nested field)



\---



\### 2. Web Scraping Data



\* Source: Books to Scrape

\* Website: https://books.toscrape.com/

\* Data Type: HTML



Fields extracted:



\* Book Title

\* Price

\* Rating



Pagination handled across multiple pages.



\---



\## ⚙️ Features \& Capabilities



* API data extraction using `requests`
* Web scraping using `BeautifulSoup`
* Data cleaning and transformation using `pandas`
* Handling of missing and inconsistent data
* Conversion of categorical data (ratings → numeric)
* Logging for monitoring pipeline execution
* Error handling for robustness
* Storage of both raw and processed datasets
* Modular and reusable function design



\---



\## Project Structure



```

api-etl-pipeline/

│

├── data/

│   ├── raw/                 # Raw extracted datasets

│   │   ├── users\_raw.csv

│   │   └── books\_raw.csv

│   │

│   ├── processed/           # Cleaned datasets

│   │   ├── users\_clean.csv

│   │   └── books\_clean.csv

│

├── logs/

│   └── api\_etl.log          # Pipeline execution logs

│

├── src/

│   └── api\_etl.py           # Main pipeline script

│

├── README.md

├── requirements.txt

└── .gitignore

```



\---



\## Key Components



\### 1. Data Extraction



\* API requests handled using `requests`

\* HTML parsing using `BeautifulSoup`

\* Pagination implemented for multi-page scraping



\---



\### 2. Data Transformation



\* Column standardization (snake\_case)

\* Missing value handling using placeholders

\* Data type conversions (price → float)

\* Mapping categorical values (ratings → numeric)



\---



\### 3. Data Loading



\* Raw data saved for traceability

\* Cleaned data saved for analysis

\* Automated directory creation for file storage



\---



\### 4. Logging \& Error Handling



\* Logging implemented using Python’s `logging` module

\* Logs stored in `logs/api\_etl.log`

\* Try/except blocks used to prevent pipeline failure



\---



\## How to Run the Project



\### 1. Clone the Repository



```

git clone https://github.com/your-username/api-etl-pipeline.git

cd api-etl-pipeline

```



\### 2. Install Dependencies



```

pip install -r requirements.txt

```



\### 3. Run the Pipeline



```

python src/api\_etl.py

```



\---



\## Output



After running the pipeline, the following files are generated:



\### Raw Data



\* `data/raw/users\_raw.csv`

\* `data/raw/books\_raw.csv`



\### Processed Data



\* `data/processed/users\_clean.csv`

\* `data/processed/books\_clean.csv`



\---



\## Data Quality Improvements



\* Removed invalid data entries

\* Standardized text fields

\* Converted inconsistent formats

\* Handled missing values without excessive data loss

\* Preserved dataset integrity by avoiding unnecessary row drops



\---



\## Challenges Faced



\* Handling missing and inconsistent data formats

\* Cleaning nested JSON fields from API responses

\* Parsing HTML elements during web scraping

\* Managing pagination across multiple pages

\* Ensuring pipeline robustness with error handling



\---



\## Key Learnings



\* Designing modular and reusable data pipelines

\* Working with APIs and web scraping techniques

\* Implementing data cleaning strategies

\* Structuring data engineering projects professionally

\* Using logging for monitoring and debugging pipelines



\---



\## Author



\*\*Abdulraheem Aiyelabegan\*\*

Aspiring Data Engineer | Database Administrator



\---



\## Acknowledgements



\* JSONPlaceholder API

\* Books to Scrape (for web scraping practice dataset)



\---



\## Note



This project is part of my journey transitioning from \*\*Database Administration to Data Engineering\*\*, where I am building and sharing real-world data projects.



