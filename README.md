# Syntecxhub Data Cleaning Utility

A lightweight, automated Python utility designed to clean synthetic banking datasets. This script handles missing data imputation, duplicate removal, column name standardization, and exports both the cleaned dataset and a comprehensive data cleaning report.

## Features

- **Automated Data Loading**: Seamlessly reads input CSV files (e.g., `banking_synthetic_data.csv`).
- **Smart Imputation**:
  - **Numerical columns**: Fills missing values with the column's **median**.
  - **Categorical columns**: Fills missing values with the column's **mode** (most frequent value).
- **Duplicate Handling**: Identifies and removes duplicate records automatically.
- **Column Standardization**:
  - Converts all column headers to lowercase.
  - Strips leading/trailing whitespaces.
  - Replaces spaces with underscores (`_`) for standard database/data-frame naming conventions.
- **DataType Normalization**: Coerces the `amount` column to a numeric data type, handling invalid entries gracefully.
- **Reporting**: Generates a detailed audit trail saved to `cleaning_report.txt`, summarising:
  - Original vs. Final row counts.
  - Missing value counts before and after the cleaning pipeline.
  - Number of duplicates removed.
  - Standardized column names list.
- **Clean Export**: Exports the final processed dataset to `cleaned_dataset.csv` without indexing.

## File Structure

```text
Syntecxhub-Datacleaningutility/
│
├── banking_synthetic_data.csv   # Original synthetic input dataset
├── cleaned_dataset.csv          # Cleaned dataset (generated)
├── cleaning_report.txt          # Summary report of cleaning metrics (generated)
├── data_cleaner.py              # Main Python processing script
├── requirements.txt             # Project dependencies list
└── README.md                    # Project documentation
```

## Prerequisites & Installation

Ensure you have Python 3.7+ installed.

1. **Clone or Download** the repository to your local machine.
2. **Install Dependencies**:
   Navigate to the project root directory and install the required packages using `pip`:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the data cleaning script from your terminal:

```bash
python data_cleaner.py
```

### Outputs
Upon successful execution, the utility will output:
1. A terminal log showing the dataset structure and cleaning stats.
2. [cleaned_dataset.csv](file:///C:/Users/dell/Desktop/Syntecxhub-Datacleaningutility/cleaned_dataset.csv): The standardized and imputed dataset.
3. [cleaning_report.txt](file:///C:/Users/dell/Desktop/Syntecxhub-Datacleaningutility/cleaning_report.txt): A text file containing the execution log and summary statistics.
"# Data-Cleaning" 
