from pyspark import SparkSession
import os
from trino.dbapi import connect
from typing import Optional

def get_spark_session():
    """ Function to get Spark session """
    try:
        spark_session = SparkSession.builder \
            .appName("DQT CLI") \
            .master(f'spark://{os.getenv("SPARK_HOST", "localhost")}:{os.getenv("SPARK_PORT", "7077")}') \
            .getOrCreate()
        return spark_session
    except Exception as e:
        raise RuntimeError(f"Failed to create Spark session: {str(e)}")
    
def get_trino_connection():
    """ Function to get Trino connection """
    try:
    
        conn = connect(
            host=os.getenv("TRINO_HOST", "localhost"),
            port=int(os.getenv("TRINO_PORT", 8080)),
            user=os.getenv("TRINO_USER", "admin"),
            catalog=os.getenv("TRINO_CATALOG", "default"),
            schema=os.getenv("TRINO_SCHEMA", "public")
        )
        return conn
    except Exception as e:
        raise RuntimeError(f"Failed to create Trino connection: {str(e)}")



