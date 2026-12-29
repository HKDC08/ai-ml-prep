WITH daily_totals AS (
SELECT
account_id,
DATE_TRUNC('day', created_at) AS txn_day,
COUNT(*) AS txn_count,
SUM(amount) AS total_amount
FROM transactions
GROUP BY account_id, DATE_TRUNC('day', created_at)
)
SELECT
account_id,
txn_day,
txn_count,
total_amount
FROM daily_totals
WHERE total_amount >= 10000
ORDER BY total_amount DESC;
