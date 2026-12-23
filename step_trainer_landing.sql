CREATE EXTERNAL TABLE IF NOT EXISTS `database-aty-udacity`.`step_trainer_landing` (
  `sensorreadingtime` bigint COMMENT 'from deserializer',
  `serialnumber` string COMMENT 'from deserializer',
  `distancefromobject` int COMMENT 'from deserializer'
)
ROW FORMAT SERDE 'org.openx.data.jsonserde.JsonSerDe'
WITH SERDEPROPERTIES (
  'paths'='sensorReadingTime,serialNumber,distanceFromObject')
STORED AS INPUTFORMAT 'org.apache.hadoop.mapred.TextInputFormat'
OUTPUTFORMAT 'org.apache.hadoop.hive.ql.io.HiveIgnoreKeyTextOutputFormat'
LOCATION 's3://aty-udacity/step_trainer/landing/'
TBLPROPERTIES ('classification' = 'json');