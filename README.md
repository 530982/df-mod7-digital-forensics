# Browser History Digital Forensics Analysis

## Project Overview
This project demonstrates a digital forensics investigation using browser history data. The goal is to analyze browsing activity, identify patterns, and detect potentially suspicious searches using Python-based forensic techniques.

This project explores automated browser history analysis using Python and Pandas, applying digital forensic timeline reconstruction techniques to new evidence.

## Evidence Source
The dataset used in this project is simulated browser history data created for educational digital forensics purposes. The data includes timestamps, visited domains, and search queries to represent realistic user browsing activity.

Simulated data was used to safely demonstrate forensic analysis techniques without exposing any personal or sensitive information.

The dataset intentionally includes:
- Normal browsing behavior
- Shopping activity
- Informational searches
- Potentially suspicious searches (e.g. recovering deleted files)

## Tools Used
- Python
- Pandas
- GitHub

### Why These Tools Were Selected
Python was selected because it is widely used in digital forensics for automation and data processing. Pandas was used to efficiently analyze structured data such as CSV files. GitHub was used to professionally document and present the project.

## Methodology
The forensic analysis script performs the following steps:
1. Loads the browser history dataset
2. Counts the most visited domains
3. Sorts browsing activity by timestamp
4. Identifies potentially suspicious search queries
5. Outputs results for forensic review

This approach simulates how investigators analyze browser history during digital forensic investigations.

## Did Things Work as Expected?
Yes. The script successfully processed the dataset and generated meaningful analysis results. The most visited domains were identified, and suspicious searches were highlighted.

## Challenges Encountered
One challenge encountered during this project was ensuring the Python environment included the required libraries. This was resolved by installing the Pandas library using pip.

Another challenge was formatting the dataset correctly so the timestamps and fields could be processed properly. This was resolved by verifying the CSV structure.

## Results
The analysis identified:
- Frequently visited domains such as google.com and amazon.com
- A timeline of browsing activity
- A potentially suspicious search related to recovering deleted files

These findings demonstrate how browser history can be used to reconstruct user actions in a forensic investigation.

## Output
The script output is saved to:

output/out.txt

This ensures results can be reviewed without executing the Python script.


## Recommendation
This approach is recommended for digital forensics investigations involving browser history analysis. Using Python and Pandas allows investigators to quickly process large datasets and identify relevant activity efficiently.


## Conclusion
This project demonstrates how browser history data can be analyzed using automated techniques to support digital forensic investigations. The approach is efficient, repeatable, and useful for identifying suspicious user activity.

## Screenshots
![alt text](screenshots/Mod7-Python.png)

![alt text](screenshots/Mod7-out.png)