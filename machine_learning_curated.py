import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from awsgluedq.transforms import EvaluateDataQuality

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

# Script generated for node Accelerometer Trusted
AccelerometerTrusted_node1798081695571 = glueContext.create_dynamic_frame.from_catalog(database="database-aty-udacity", table_name="accelerometer_trusted", transformation_ctx="AccelerometerTrusted_node1798081695571")

# Script generated for node Step Trainer Trusted
StepTrainerTrusted_node1798081692357 = glueContext.create_dynamic_frame.from_catalog(database="database-aty-udacity", table_name="step_trainer_trusted", transformation_ctx="StepTrainerTrusted_node1798081692357")

# Script generated for node Join
Join_node1798081791761 = Join.apply(frame1=AccelerometerTrusted_node1798081695571, frame2=StepTrainerTrusted_node1798081692357, keys1=["timestamp"], keys2=["sensorreadingtime"], transformation_ctx="Join_node1798081791761")

# Script generated for node Machine Learning
EvaluateDataQuality().process_rows(frame=Join_node1798081791761, ruleset=DEFAULT_DATA_QUALITY_RULESET, publishing_options={"dataQualityEvaluationContext": "EvaluateDataQuality_node1798074833839", "enableDataQualityResultsPublishing": True}, additional_options={"dataQualityResultsPublishing.strategy": "BEST_EFFORT", "observations.scope": "ALL"})
MachineLearning_node1798081928343 = glueContext.getSink(path="s3://aty-udacity/step_trainer/machine-learning/", connection_type="s3", updateBehavior="UPDATE_IN_DATABASE", partitionKeys=[], enableUpdateCatalog=True, transformation_ctx="MachineLearning_node1798081928343")
MachineLearning_node1798081928343.setCatalogInfo(catalogDatabase="database-aty-udacity",catalogTableName="machine_learning_curated")
MachineLearning_node1798081928343.setFormat("glueparquet", compression="snappy")
MachineLearning_node1798081928343.writeFrame(Join_node1798081791761)
job.commit()