import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from awsgluedq.transforms import EvaluateDataQuality
from awsglue import DynamicFrame

def sparkSqlQuery(glueContext, query, mapping, transformation_ctx) -> DynamicFrame:
    for alias, frame in mapping.items():
        frame.toDF().createOrReplaceTempView(alias)
    result = spark.sql(query)
    return DynamicFrame.fromDF(result, glueContext, transformation_ctx)
args = getResolvedOptions(sys.argv, ['JOB_NAME'])
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# Default ruleset used by all target nodes with data quality enabled
DEFAULT_DATA_QUALITY_RULESET = """
    Rules = [
        ColumnCount > 0
    ]
"""

# Script generated for node Step Trainer Landing
StepTrainerLanding_node1798076849241 = glueContext.create_dynamic_frame.from_catalog(database="database-aty-udacity", table_name="step_trainer_landing", transformation_ctx="StepTrainerLanding_node1798076849241")

# Script generated for node Customer Curated
CustomerCurated_node1798076518240 = glueContext.create_dynamic_frame.from_catalog(database="database-aty-udacity", table_name="customer_curated", transformation_ctx="CustomerCurated_node1798076518240")

# Script generated for node Renamed keys for Join
RenamedkeysforJoin_node1798080328605 = ApplyMapping.apply(frame=StepTrainerLanding_node1798076849241, mappings=[("sensorreadingtime", "long", "right_sensorreadingtime", "long"), ("serialnumber", "string", "right_serialnumber", "string"), ("distancefromobject", "int", "right_distancefromobject", "int")], transformation_ctx="RenamedkeysforJoin_node1798080328605")

# Script generated for node Join
Join_node1798079479317 = Join.apply(frame1=CustomerCurated_node1798076518240, frame2=RenamedkeysforJoin_node1798080328605, keys1=["serialnumber"], keys2=["right_serialnumber"], transformation_ctx="Join_node1798079479317")

# Script generated for node Drop Customer Fields
SqlQuery543 = '''
select right_sensorreadingtime as sensorreadingtime, right_serialnumber as serialnumber, right_distancefromobject as distancefromobject from myDataSource;
'''
DropCustomerFields_node1798077888734 = sparkSqlQuery(glueContext, query = SqlQuery543, mapping = {"myDataSource":Join_node1798079479317}, transformation_ctx = "DropCustomerFields_node1798077888734")

# Script generated for node Step Trainer Trusted
EvaluateDataQuality().process_rows(frame=DropCustomerFields_node1798077888734, ruleset=DEFAULT_DATA_QUALITY_RULESET, publishing_options={"dataQualityEvaluationContext": "EvaluateDataQuality_node1798075365834", "enableDataQualityResultsPublishing": True}, additional_options={"dataQualityResultsPublishing.strategy": "BEST_EFFORT", "observations.scope": "ALL"})
StepTrainerTrusted_node1798077264252 = glueContext.getSink(path="s3://aty-udacity/step_trainer/trusted/", connection_type="s3", updateBehavior="UPDATE_IN_DATABASE", partitionKeys=[], enableUpdateCatalog=True, transformation_ctx="StepTrainerTrusted_node1798077264252")
StepTrainerTrusted_node1798077264252.setCatalogInfo(catalogDatabase="database-aty-udacity",catalogTableName="step_trainer_trusted")
StepTrainerTrusted_node1798077264252.setFormat("glueparquet", compression="snappy")
StepTrainerTrusted_node1798077264252.writeFrame(DropCustomerFields_node1798077888734)
job.commit()