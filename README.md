# 🚨 Event-Driven Financial Fraud Pipeline on AWS

An end-to-end event-driven AWS Data Engineering project that automates financial transaction processing using serverless services. The pipeline validates uploaded CSV files, converts them into Parquet format through multiple AWS Glue jobs, and orchestrates the workflow using Amazon EventBridge, AWS Lambda, and Amazon SQS.

---

# 📖 Project Overview

This project demonstrates how to build a scalable, fault-tolerant, event-driven data pipeline on AWS for processing financial transaction data.

The pipeline automatically:

- Validates uploaded CSV files
- Performs multi-stage ETL processing
- Converts CSV to Parquet
- Stores data in secure S3 buckets
- Triggers downstream jobs automatically
- Sends success/failure notifications
- Enables analytics-ready datasets

---

# 🏗️ Architecture

![Architecture](Architecture/aws-data-pipeline-architecture.png)

---

# 🔄 Pipeline Workflow

## Stage 1 – Data Ingestion

1. User uploads a CSV transaction file to the **S3 Input Bucket**.
2. Amazon SQS receives a notification.
3. Lambda Function 1 validates the file.
4. Lambda triggers **AWS Glue Job 1**.
5. Glue Job 1:
   - Reads CSV from the Input Bucket
   - Performs initial validation
   - Copies the validated file to the **Temporary S3 Bucket**

---

## Event Notification 1

After Glue Job 1 completes:

- Amazon EventBridge detects the successful Glue job.
- EventBridge triggers **Lambda Notification Function**.
- Lambda publishes a message to **Amazon SNS**.
- SNS sends an email notification indicating successful completion.

---

## Stage 2 – CSV to Parquet Processing

1. Amazon EventBridge Scheduler starts the workflow.
2. AWS Glue Workflow triggers **Glue Job 2**.
3. Glue Job 2:
   - Reads CSV from the Temporary Bucket
   - Converts CSV into Parquet
   - Stores Parquet files in the Secure S3 Bucket

---

## Event Notification 2

After Glue Job 2 finishes:

- EventBridge captures the success event.
- Lambda Notification Function is triggered.
- Amazon SNS sends a success email.

---

## Stage 3 – Final Processing

1. EventBridge Event Pattern Rule triggers Lambda Function 3.
2. Lambda starts **Glue Job 3**.
3. Glue Job 3:
   - Reads Parquet from the Secure Bucket
   - Performs final transformations
   - Removes duplicates
   - Handles missing values
   - Writes final Parquet files to the Confirm Bucket

---

# 🗂️ Storage Layers

| Bucket | Purpose |
|---------|----------|
| S3 Input Bucket | Raw uploaded CSV files |
| S3 Temporary Bucket | Validated raw CSV |
| S3 Secured Bucket | Converted Parquet files |
| S3 Confirm Bucket | Final transformed Parquet dataset |

---

# ☁️ AWS Services Used

- Amazon S3
- Amazon SQS
- AWS Lambda
- AWS Glue
- AWS Glue Workflow
- Amazon EventBridge
- Amazon EventBridge Scheduler
- Amazon SNS
- AWS IAM
- Amazon CloudWatch

---

# 📂 Repository Structure

```
Event-Driven-Financial-Fraud-Pipeline/
│
├── Architecture/
│   └── aws-data-pipeline-architecture.png
│
├── Glue/
│   ├── GlueJob1/
│   ├── GlueJob2/
│   └── GlueJob3/
│
├── Lambda/
│   ├── ValidatorLambda/
│   ├── NotificationLambda/
│   └── TriggerGlue3Lambda/
│
├── s3 buckets
│
├──eventbridge
│
├──amazon sns
|---glue workflows
|---.gitignore
|
│
└── README.md
```

---

# 🚀 Features

- Event-driven architecture
- Serverless data pipeline
- Automated ETL
- CSV validation
- CSV to Parquet conversion
- Multi-stage Glue Jobs
- EventBridge orchestration
- Secure S3 storage layers
- SNS email notifications
- Scalable and fault-tolerant workflow

---

# 📊 Pipeline Summary

| Step | Description |
|------|-------------|
| 1 | Upload CSV to S3 Input Bucket |
| 2 | Amazon SQS receives message |
| 3 | Lambda validates file |
| 4 | Lambda triggers Glue Job 1 |
| 5 | Glue Job 1 writes validated CSV to Temporary Bucket |
| 6 | EventBridge sends success notification |
| 7 | EventBridge Scheduler triggers Glue Workflow |
| 8 | Glue Job 2 converts CSV to Parquet |
| 9 | EventBridge triggers Lambda 3 |
| 10 | Glue Job 3 performs final transformations |
| 11 | Final Parquet stored in Confirm Bucket |

---

# 💡 Key Benefits

- Event-driven orchestration
- Automated ETL processing
- Serverless architecture
- Highly scalable
- Secure data storage
- Near real-time notifications
- Decoupled architecture
- Cost optimized
- Analytics-ready datasets

---

# 🛠️ Future Enhancements

- Amazon Athena analytics
- AWS Glue Data Catalog
- Amazon QuickSight dashboards
- Fraud detection using Amazon SageMaker
- Infrastructure as Code with Terraform
- CI/CD using GitHub Actions

---

# 👩‍💻 Author

**Chinmayee Maharana**

**GitHub:** https://github.com/chinmayeeM220

**LinkedIn:** https://www.linkedin.com/in/chinmayee-maharana

---

## ⭐ If you found this project useful, please consider giving it a Star!# 🚨 Event-Driven Financial Fraud Pipeline on AWS

An end-to-end event-driven AWS Data Engineering project that automates financial transaction processing using serverless services. The pipeline validates uploaded CSV files, converts them into Parquet format through multiple AWS Glue jobs, and orchestrates the workflow using Amazon EventBridge, AWS Lambda, and Amazon SQS.

---

# 📖 Project Overview

This project demonstrates how to build a scalable, fault-tolerant, event-driven data pipeline on AWS for processing financial transaction data.

The pipeline automatically:

- Validates uploaded CSV files
- Performs multi-stage ETL processing
- Converts CSV to Parquet
- Stores data in secure S3 buckets
- Triggers downstream jobs automatically
- Sends success/failure notifications
- Enables analytics-ready datasets

---

# 🏗️ Architecture

![Architecture](Architecture/aws-data-pipeline-architecture.png)

---

# 🔄 Pipeline Workflow

## Stage 1 – Data Ingestion

1. User uploads a CSV transaction file to the **S3 Input Bucket**.
2. Amazon SQS receives a notification.
3. Lambda Function 1 validates the file.
4. Lambda triggers **AWS Glue Job 1**.
5. Glue Job 1:
   - Reads CSV from the Input Bucket
   - Performs initial validation
   - Copies the validated file to the **Temporary S3 Bucket**

---

## Event Notification 1

After Glue Job 1 completes:

- Amazon EventBridge detects the successful Glue job.
- EventBridge triggers **Lambda Notification Function**.
- Lambda publishes a message to **Amazon SNS**.
- SNS sends an email notification indicating successful completion.

---

## Stage 2 – CSV to Parquet Processing

1. Amazon EventBridge Scheduler starts the workflow.
2. AWS Glue Workflow triggers **Glue Job 2**.
3. Glue Job 2:
   - Reads CSV from the Temporary Bucket
   - Converts CSV into Parquet
   - Stores Parquet files in the Secure S3 Bucket

---

## Event Notification 2

After Glue Job 2 finishes:

- EventBridge captures the success event.
- Lambda Notification Function is triggered.
- Amazon SNS sends a success email.

---

## Stage 3 – Final Processing

1. EventBridge Event Pattern Rule triggers Lambda Function 3.
2. Lambda starts **Glue Job 3**.
3. Glue Job 3:
   - Reads Parquet from the Secure Bucket
   - Performs final transformations
   - Removes duplicates
   - Handles missing values
