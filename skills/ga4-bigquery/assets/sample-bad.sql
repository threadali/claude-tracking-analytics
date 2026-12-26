-- Revenue by channel, written in a hurry
SELECT
  traffic_source.medium AS medium,
  DATE(TIMESTAMP_MICROS(event_timestamp)) AS day,
  SUM(ecommerce.purchase_revenue) AS revenue
FROM `your-project.analytics_123456789.events_*`
WHERE event_name = 'purchase'
GROUP BY medium, day;
