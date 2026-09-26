# Telecom Network Data Analytics

&nbsp;&nbsp;&nbsp;&nbsp; &nbsp;&nbsp;&nbsp;&nbsp;Telecom Network Data Analytics is an end-to-end cloud-based data analytics project developed using Python, Amazon Web Services (AWS), and Microsoft Power BI to analyze telecom network performance and transform raw network data into meaningful and interactive insights.

&nbsp;&nbsp;&nbsp;&nbsp; &nbsp;&nbsp;&nbsp;&nbsp;The project uses a synthetic telecom dataset containing 100,000 records representing network activity across subscribers, network towers, regions, and different network technologies such as 4G and 5G. The dataset contains important telecom parameters including Subscriber ID, Tower ID, Region, Timestamp, Network Type, Signal Strength, Latency, Packet Loss, Data Usage, Call Duration, and Dropped Calls, providing a structured foundation for analyzing different aspects of network quality and performance.

&nbsp;&nbsp;&nbsp;&nbsp; &nbsp;&nbsp;&nbsp;&nbsp;The complete data pipeline begins with Python, Pandas, and NumPy, which are used to generate and prepare the telecom dataset. The raw data is then uploaded and stored securely in Amazon S3. AWS IAM is used to manage the required permissions, while AWS Glue Crawlers automatically discover the structure and schema of the data. The discovered metadata is maintained using the AWS Glue Data Catalog.

&nbsp;&nbsp;&nbsp;&nbsp; &nbsp;&nbsp;&nbsp;&nbsp;The raw telecom data is processed using AWS Glue ETL, where the data is transformed from CSV into the Parquet format for analytical processing. The processed data is stored back in Amazon S3 and cataloged for querying. Amazon Athena is then used as the serverless SQL analytics layer to perform queries and analyze important network performance metrics such as regional latency, signal strength, packet loss, dropped-call rate, data usage, tower performance, and 4G versus 5G network performance.

&nbsp;&nbsp;&nbsp;&nbsp; &nbsp;&nbsp;&nbsp;&nbsp;The analytical data is connected to Microsoft Power BI through ODBC, where an interactive dashboard is developed to present the results in a clear and understandable manner. The dashboard includes KPI cards, regional performance analysis, 4G versus 5G comparisons, packet-loss analysis, data-usage visualization, tower-level performance, and interactive filters for exploring the network data.

&nbsp;&nbsp;&nbsp;&nbsp; &nbsp;&nbsp;&nbsp;&nbsp;The overall project demonstrates a complete cloud-based data engineering and business intelligence workflow, starting from raw telecom data generation and cloud storage to data processing, SQL analytics, and interactive visualization.

## Architecture

![Telecom Network Data Analytics Architecture](media/01-architecture.png)

## AWS Services Used

* **Amazon S3** — Data storage
* **AWS IAM** — Access management
* **AWS Glue Crawler** — Schema discovery
* **AWS Glue Data Catalog** — Metadata management
* **AWS Glue ETL** — Data processing
* **Amazon Athena** — SQL analytics

## Power BI Dashboard

The final Power BI dashboard provides:

* Network performance KPIs
* Regional latency analysis
* 4G vs 5G comparison
* Packet loss analysis
* Dropped call rate
* Data usage analysis
* Tower-level performance
* Interactive filters

## Objective

The main objective is to build a complete cloud-based analytics pipeline that transforms raw telecom data into meaningful network performance insights using AWS cloud services, SQL analytics, and Power BI visualization.

## Future Enhancements
* Network performance prediction using Machine Learning
* Network anomaly detection
* Real-time telecom data processing
* Advanced geographic analysis
* Automated data and dashboard refresh
* Predictive analysis for dropped calls and network congestion
---
