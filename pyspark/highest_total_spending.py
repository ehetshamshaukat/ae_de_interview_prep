from pyspark.sql import SparkSession
from pyspark.sql.functions import col,sum

spark = SparkSession.builder.appName('highest_total_spending').getOrCreate()

column = ['order_id', 'customer_id', 'customer_name', 'city', 'amount']
data = [ ( 1, 101,  'Amit' , 'Mumbai' , 5000 ),
         ( 2,102 , 'Priya' , 'Pune' , 7000 ),
         ( 3,101 , 'Amit' , 'Mumbai' , 8000 ),
         ( 4, 103 , 'Rahul' , 'Delhi' , 9000 ),
         ( 5, 102 , 'Priya' , 'Pune' , 6000 ),
         ( 6, 104 , 'Sneha' , 'Bangalore' , 4000 ),
         ( 7, 103, 'Rahul', 'Delhi', 5000 ),
         ( 8,105,'Karan', 'Hyderabad', 3000 )
]

df=spark.createDataFrame(data,column)
df.show()

df.groupBy(['customer_id','customer_name'])\
.agg(sum('amount').alias('total_amount'))\
.orderBy(col('total_amount')\
.desc())\
.limit(1)\
.show()
