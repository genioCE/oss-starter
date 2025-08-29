{{ config(materialized='table', schema='gold') }}
with s as (
  select * from {{ ref('well_tests') }}
)
select
  well_id,
  date_trunc('day', dt) as day,
  avg(oil_rate) as oil_rate_avg,
  avg(gas_rate) as gas_rate_avg,
  avg(water_rate) as water_rate_avg,
  avg(tubing_pressure) as tubing_pressure_avg,
  avg(casing_pressure) as casing_pressure_avg
from s
group by 1,2
