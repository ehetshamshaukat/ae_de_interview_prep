from pyspark.sql import SparkSession
from pyspark.function import Function 

s = SparkSession.builder.appName('second_highest_salary').getOrCreate()

df = s.createDataFrame()