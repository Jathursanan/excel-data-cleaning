 
# Excel Data Cleaning Automation
 
A Python-based automation tool designed to clean Excel spreadsheets efficiently and reduce manual data-cleaning work.
 
## Project Overview
 
This project demonstrates how Python and Pandas can automate common Excel data-cleaning tasks.
 
It processes spreadsheet data, handles missing values, removes duplicate records, and exports a cleaned Excel file.
 
## Key Features
 
- Read Excel spreadsheet files.
- Identify missing data.
- Fill missing Age values using the median.
- Replace missing City values with "Unknown".
- Remove duplicate records.
- Export cleaned data into a new Excel file.
 
## Technologies Used
 
- Python 3
- Pandas
- OpenPyXL
- Visual Studio Code
 
## Project Structure
 
```text
Excel_Data_Cleaning/
│
├── Input/
│   └── input.xlsx
│
├── Output/
│   └── cleaned_output.xlsx
│
├── Src/
│   └── main.py
│
├── README.md
└── requirements.txt
```
 
## Installation
 
Make sure Python is installed on your computer.
 
Install the required libraries:
 
```bash
pip install -r requirements.txt
```
 
## How to Use
 
1. Download or copy this project.
2. Place your Excel spreadsheet in the `Input` folder.
3. Rename the file to `input.xlsx`.
4. Open the project in VS Code.
5. Run the following command:
 
```bash
python Src/main.py
```
 
6. Find your cleaned Excel spreadsheet in the `Output` folder.
 
## Example
 
### Input Data
 
Name	Age	City	Salary
Jathu	20	Colombo	50000
Jeno	22	Kandy	45000
John	25	Galle	60000
Loji	30	Colombo	50000
Jeri			40000
Ovin	30	Galle	60000
 
### Cleaning Operations
 
- Missing Age values are replaced with the median.
- Missing City values are replaced with "Unknown".
- Duplicate records are removed.
 
### Output
 
A new Excel file named `cleaned_output.xlsx` is generated automatically.
 
## Project Benefits
 
- Reduces repetitive manual work.
- Improves data consistency.
- Saves time when processing spreadsheets.
- Demonstrates practical Python automation skills.
 
## Author
 
Python Excel Automation Portfolio Project.
 
## License
 
This project is available for educational and portfolio demonstration purposes.
 
