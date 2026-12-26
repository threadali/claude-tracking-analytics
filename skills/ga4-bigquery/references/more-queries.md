# More GA4 BigQuery queries

Health checks first, then analysis, then the summary table. Field names were checked against Google's export schema page (support.google.com/analytics/answer/7029846) on 26 December 2026. The queries were not run on a live dataset. Change the project, dataset number and dates, and run on one day first.

## Missing or thin days
Run before any other query on a new range. A missing date means a stopped export or no data.

```sql
SELECT
  d AS day,
  IFNULL(events, 0) AS events
FROM UNNEST(GENERATE_DATE_ARRAY('2026-11-01', '2026-11-28')) AS d
LEFT JOIN (
  SELECT PARSE_DATE('%Y%m%d', _TABLE_SUFFIX) AS day, COUNT(*) AS events
  FROM `your-project.analytics_123456789.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20261101' AND '20261128'
  GROUP BY day
) AS t ON t.day = d
ORDER BY day;
```

## Purchase health
Counts what the revenue query leaves out, so nobody trusts a total with holes.

```sql
SELECT
  COUNT(*) AS purchase_events,
  COUNTIF(IFNULL(ecommerce.transaction_id, '') IN ('', '(not set)')) AS without_id,
  COUNT(DISTINCT NULLIF(NULLIF(ecommerce.transaction_id, ''), '(not set)')) AS different_ids,
  COUNTIF(IFNULL(ecommerce.purchase_revenue, 0) = 0) AS without_revenue
FROM `your-project.analytics_123456789.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20261101' AND '20261128'
  AND event_name = 'purchase';
```

## Events without a browser id or session
Hits sent under advanced consent mode by people who declined can carry no id. They cannot be sessions, so count them apart.

```sql
SELECT
  privacy_info.analytics_storage AS analytics_consent,
  COUNT(*) AS events,
  COUNTIF(user_pseudo_id IS NULL) AS without_person,
  COUNTIF((SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'ga_session_id') IS NULL) AS without_session
FROM `your-project.analytics_123456789.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20261101' AND '20261107'
GROUP BY analytics_consent;
```

## Products sold
Orders are reduced to one row for each id before items are opened, so a repeat does not sell the product twice.

```sql
WITH orders AS (
  SELECT ecommerce.transaction_id AS transaction_id, items
  FROM `your-project.analytics_123456789.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20261101' AND '20261128'
    AND event_name = 'purchase'
    AND ecommerce.transaction_id NOT IN ('', '(not set)')
  QUALIFY ROW_NUMBER() OVER (PARTITION BY ecommerce.transaction_id ORDER BY event_timestamp) = 1
)
SELECT
  i.item_id,
  ANY_VALUE(i.item_name) AS item_name,
  COUNT(DISTINCT transaction_id) AS orders,
  SUM(i.quantity) AS units,
  ROUND(SUM(i.item_revenue), 2) AS item_revenue
FROM orders, UNNEST(items) AS i
GROUP BY i.item_id
ORDER BY item_revenue DESC
LIMIT 50;
```

## Channel paths before a purchase
Gives the path, conversions and value columns that the path script in `attribution-analysis` reads. Looks back over the range you load, so start the range one buying cycle before the first purchase that counts. The channel here is source and medium, because Google's schema page lists no channel group field in this record. If your schema tab shows one, use it.

```sql
WITH sessions AS (
  SELECT
    user_pseudo_id,
    (SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'ga_session_id') AS session_id,
    MIN(event_timestamp) AS started,
    CONCAT(
      IFNULL(ANY_VALUE(session_traffic_source_last_click.cross_channel_campaign.source), 'unknown'), ' / ',
      IFNULL(ANY_VALUE(session_traffic_source_last_click.cross_channel_campaign.medium), 'unknown')
    ) AS channel
  FROM `your-project.analytics_123456789.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20261001' AND '20261128'
    AND user_pseudo_id IS NOT NULL
  GROUP BY user_pseudo_id, session_id
),
orders AS (
  SELECT
    user_pseudo_id,
    ecommerce.transaction_id AS transaction_id,
    MIN(event_timestamp) AS bought,
    MAX(ecommerce.purchase_revenue) AS revenue
  FROM `your-project.analytics_123456789.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20261101' AND '20261128'
    AND event_name = 'purchase'
    AND ecommerce.transaction_id NOT IN ('', '(not set)')
  GROUP BY user_pseudo_id, transaction_id
),
joined AS (
  SELECT
    o.transaction_id,
    o.revenue,
    STRING_AGG(s.channel, ' > ' ORDER BY s.started) AS path
  FROM orders AS o
  JOIN sessions AS s
    ON s.user_pseudo_id = o.user_pseudo_id
   AND s.started <= o.bought
   AND s.started >= o.bought - 30 * 24 * 60 * 60 * 1000000
  GROUP BY o.transaction_id, o.revenue
)
SELECT path, COUNT(*) AS conversions, ROUND(SUM(revenue), 2) AS value
FROM joined
GROUP BY path
ORDER BY conversions DESC
LIMIT 200;
```

## Do people come back
Share of each week's new people seen again in later weeks. Browsers that clear cookies count as new people, so read it as a floor.

```sql
WITH seen AS (
  SELECT
    user_pseudo_id,
    DATE_TRUNC(PARSE_DATE('%Y%m%d', event_date), WEEK(MONDAY)) AS week,
    LOGICAL_OR(event_name = 'first_visit') AS is_new
  FROM `your-project.analytics_123456789.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260907' AND '20261129'
    AND user_pseudo_id IS NOT NULL
  GROUP BY user_pseudo_id, week
),
firsts AS (
  SELECT user_pseudo_id, MIN(week) AS first_week
  FROM seen
  WHERE is_new
  GROUP BY user_pseudo_id
)
SELECT
  first_week,
  DATE_DIFF(week, first_week, WEEK(MONDAY)) AS weeks_later,
  COUNT(DISTINCT user_pseudo_id) AS people
FROM firsts
JOIN seen USING (user_pseudo_id)
WHERE week >= first_week
GROUP BY first_week, weeks_later
ORDER BY first_week, weeks_later;
```

## Days from first visit to purchase
Sets the attribution window from your own buyers.

```sql
WITH people AS (
  SELECT
    user_pseudo_id,
    MIN(IF(event_name = 'first_visit', event_timestamp, NULL)) AS first_seen,
    MIN(IF(event_name = 'purchase', event_timestamp, NULL)) AS first_order
  FROM `your-project.analytics_123456789.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260901' AND '20261128'
    AND event_name IN ('first_visit', 'purchase')
  GROUP BY user_pseudo_id
)
SELECT
  COUNT(*) AS buyers,
  APPROX_QUANTILES((first_order - first_seen) / 86400000000, 100)[OFFSET(50)] AS median_days,
  APPROX_QUANTILES((first_order - first_seen) / 86400000000, 100)[OFFSET(90)] AS ninety_percent_within_days
FROM people
WHERE first_order >= first_seen;
```

## Daily summary table
One small table for dashboards. Schedule it daily to rewrite the last four days, because late events still arrive. The `DELETE` and `INSERT` need a project with billing on. The free sandbox refuses them.

```sql
CREATE TABLE IF NOT EXISTS `your-project.reporting.ga4_daily` (
  day DATE, channel STRING, sessions INT64, leads INT64, orders INT64
)
PARTITION BY day;

DELETE FROM `your-project.reporting.ga4_daily`
WHERE day >= DATE_SUB(CURRENT_DATE(), INTERVAL 4 DAY);

INSERT INTO `your-project.reporting.ga4_daily`
WITH s AS (
  SELECT
    MIN(PARSE_DATE('%Y%m%d', event_date)) AS day,
    CONCAT(user_pseudo_id, '-', CAST((
      SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'ga_session_id'
    ) AS STRING)) AS session_key,
    CONCAT(
      IFNULL(ANY_VALUE(session_traffic_source_last_click.cross_channel_campaign.source), 'unknown'), ' / ',
      IFNULL(ANY_VALUE(session_traffic_source_last_click.cross_channel_campaign.medium), 'unknown')
    ) AS channel,
    COUNTIF(event_name = 'generate_lead') AS leads,
    COUNT(DISTINCT IF(event_name = 'purchase', NULLIF(ecommerce.transaction_id, ''), NULL)) AS orders
  FROM `your-project.analytics_123456789.events_*`
  WHERE _TABLE_SUFFIX BETWEEN FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 4 DAY))
    AND FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 1 DAY))
  GROUP BY session_key
)
SELECT day, channel, COUNT(*), SUM(leads), SUM(orders)
FROM s
WHERE session_key IS NOT NULL
GROUP BY day, channel;
```

- A session that crosses midnight at the edge of the four days can be split. Accept it, or load one more day and leave its first day out.
- An order repeated in another session counts in both. For exact orders keep a separate order table.
- The statement writes to your project. Run it only with the owner's yes.
