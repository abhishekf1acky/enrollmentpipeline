from pyspark.sql import SparkSession
from dotenv import load_dotenv 
import os
from config import jdbc_url, connection_properties
import matplotlib.pyplot as plt

# Load environment variables from .env file
load_dotenv()

# Initialize Spark session with MySQL connector
spark = SparkSession.builder \
    .appName("Enrollment ETL") \
    .config("spark.jars", os.getenv('JAR_PATH')) \
    .getOrCreate()

# Read CSV file into DataFrame
df = spark.read.csv(
    os.getenv('CSV_FILE_PATH') + 'healthcare_dataset.csv', 
    header=True, inferSchema=True)

# Rename columns to remove spaces
df = df.withColumnRenamed("Blood Type", "BloodType") \
              .withColumnRenamed("Medical Condition", "MedicalCondition") \
              .withColumnRenamed("Date of Admission", "DateOfAdmission") \
              .withColumnRenamed("Insurance Provider", "InsuranceProvider") \
              .withColumnRenamed("Billing Amount", "BillingAmount") \
              .withColumnRenamed("Room Number", "RoomNumber") \
              .withColumnRenamed("Admission Type", "AdmissionType") \
              .withColumnRenamed("Discharge Date", "DischargeDate") \
              .withColumnRenamed("Test Results", "TestResults")

df = df.filter(df['age'] >= 60).sort(df["age"], ascending=True)

# Show schema and sample data
df.printSchema()
df.show() 

# Write DataFrame to MySQL database
try:
    df.write.jdbc(
        url=jdbc_url,
        table=os.getenv('DB_TABLE'),
        mode="append",
        properties=connection_properties
    )
    print("Data written to the database successfully.")
except Exception as e:
    print(f"Error writing data to the database: {e}")
finally:
    print("ETL process completed.")
    
# Stop the Spark session
spark.stop()