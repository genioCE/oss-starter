{{ config(materialized='table', schema='silver') }}
with src as (
  select * from iceberg.silver.well_tests_cdc
)
select
  cast(well_id as varchar) as well_id,
  cast(dt as timestamp) as dt,
  cast(oil_rate as double) as oil_rate,
  cast(gas_rate as double) as gas_rate,
  cast(water_rate as double) as water_rate,
  cast(tubing_pressure as double) as tubing_pressure,
  cast(casing_pressure as double) as casing_pressure
from src
