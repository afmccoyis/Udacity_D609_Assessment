CREATE EXTERNAL TABLE IF NOT EXISTS `database-aty-udacity`.`accelerometer_landing` (
  `user` string COMMENT 'from deserializer',
  `timestamp` bigint COMMENT 'from deserializer',
  `x` float COMMENT 'from deserializer',
  `y` float COMMENT 'from deserializer',
  `z` float COMMENT 'from deserializer'
)
ROW FORMAT SERDE 'org.openx.data.jsonserde.JsonSerDe'
WITH SERDEPROPERTIES (
  'paths'='user,timestamp,x,y,z')
STORED AS INPUTFORMAT 'org.apache.hadoop.mapred.TextInputFormat'
OUTPUTFORMAT 'org.apache.hadoop.hive.ql.io.HiveIgnoreKeyTextOutputFormat'
LOCATION 's3://aty-udacity/accelerometer/landing/'
TBLPROPERTIES ('classification' = 'json');