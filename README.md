# STEDI Human Balance Analytics Lakehouse

## Overview
This repository contains the AWS Glue, Amazon S3, and Amazon Athena assets for building the STEDI Human Balance Analytics data lakehouse. The pipeline ingests raw JSON data into a **landing** zone, filters and cleanses records into a **trusted** zone, and produces **curated** datasets ready for machine learning analysis.

## AWS Configuration
- **S3 Bucket:** `s3://aty-udacity/`
- **AWS Glue / Athena Database:** `database-aty-udacity`

## Repository Structure

### SQL DDL Scripts (Landing Zone)
| File | Description | S3 Location |
| --- | --- | --- |
| `customer_landing.sql` | Creates the external `customer_landing` table using `JsonSerDe`. | `s3://aty-udacity/customer/landing/` |
| `accelerometer_landing.sql` | Creates the external `accelerometer_landing` table using `JsonSerDe`. | `s3://aty-udacity/accelerometer/landing/` |
| `step_trainer_landing.sql` | Creates the external `step_trainer_landing` table using `JsonSerDe`. | `s3://aty-udacity/step_trainer/landing/` |

### AWS Glue PySpark ETL Jobs
| File | Source(s) | Target Table / Layer | Purpose |
| --- | --- | --- | --- |
| `customer_landing_to_trusted.py` | `customer_landing` | `customer_trusted` | Filters customers who opted in to share data for research (`shareWithResearchAsOfDate` is non-null and non-zero). |
| `accelerometer_landing_to_trusted.py` | `accelerometer_landing`, `customer_trusted` | `accelerometer_trusted` | Keeps only accelerometer readings from consenting customers. |
| `customer_trusted_to_curated.py` | `customer_trusted`, `accelerometer_trusted` | `customer_curated` | Identifies consenting customers who also have accelerometer data. |
| `Step_Trainer_Landing_to_Trusted.py` | `step_trainer_landing`, `customer_curated`, `accelerometer_trusted` | `step_trainer_trusted` | Filters step trainer sensor readings to matching timestamps/customers for trusted storage. |
| `machine_learning_curated.py` | `step_trainer_trusted`, `accelerometer_trusted` | `machine_learning_curated` | Joins step trainer and accelerometer readings on timestamp to build the curated ML dataset. |

### Verification Screenshots
- `customer_trusted.png`
- `accelerometer_trusted.png`
- `customer_curated.png`
- `step_trainer_trusted.png`
- `machine_learning_curated.png`

## How to Run
1. **Upload raw data** to the corresponding `landing/` prefixes inside `s3://aty-udacity/`.
2. **Create landing tables** in Amazon Athena using the `*.sql` scripts against the `database-aty-udacity` database.
3. **Run the AWS Glue jobs in order:**
   1. `customer_landing_to_trusted.py`
   2. `accelerometer_landing_to_trusted.py`
   3. `customer_trusted_to_curated.py`
   4. `Step_Trainer_Landing_to_Trusted.py`
   5. `machine_learning_curated.py`
4. **Verify results** in Amazon Athena by querying each table (`SELECT COUNT(*) ...` and sample previews).

## Notes
- Table column names created via Athena DDL are lowercase; reference them consistently in downstream SQL and Spark joins.
- When re-running batch Glue jobs into S3 Parquet prefixes, ensure deduplication or overwrite behavior is handled so records are not duplicated.