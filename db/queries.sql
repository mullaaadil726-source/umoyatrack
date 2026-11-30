-- UmoyaTrack example SQL queries (read-only).
-- Each query starts with a "-- Q<n>:" title line. Values from users would always be
-- passed as parameters (UP-03); the fixed values here are only for demonstration.

-- Q1: Customers and their contact details
SELECT customer_id, company_name, contact_person, town
  FROM customers
 ORDER BY customer_id;

-- Q2: Waybill list with customer, route, weight, fee and current status
SELECT w.waybill_number AS waybill,
       c.company_name   AS customer,
       w.destination_town AS destination,
       w.zone_code      AS zone,
       w.service_code   AS service,
       w.actual_kg      AS kg,
       w.band_code      AS band,
       printf('%.2f', w.fee_cents / 100.0) AS fee_rand,
       w.current_status AS status
  FROM waybills w
  JOIN customers c ON c.customer_id = w.customer_id
 ORDER BY w.waybill_id;

-- Q3: Status summary, number of parcels in each status (FR-24)
SELECT s.status_code AS status,
       COUNT(w.waybill_id) AS parcels
  FROM statuses s
  LEFT JOIN waybills w ON w.current_status = s.status_code
 GROUP BY s.status_code, s.sort_order
 ORDER BY s.sort_order;

-- Q4: Revenue per customer for November 2026 (FR-25)
SELECT customer_id, company_name, waybill_count, printf('%.2f', revenue_rand) AS revenue_rand
  FROM v_revenue_by_customer_month
 WHERE month = '2026-11'
 ORDER BY customer_id;

-- Q5: Grand total revenue for November 2026
SELECT printf('%.2f', SUM(fee_cents) / 100.0) AS total_rand,
       COUNT(*) AS waybills
  FROM waybills
 WHERE substr(created_at, 1, 7) = '2026-11';

-- Q6: Full status history of waybill UMY-000004 (S04, returned to sender)
SELECT h.history_id AS id,
       COALESCE(h.old_status, '-') AS old_status,
       h.new_status,
       COALESCE(u.username, 'system') AS changed_by,
       h.changed_at
  FROM status_history h
  LEFT JOIN users u ON u.user_id = h.changed_by
 WHERE h.waybill_id = (SELECT waybill_id FROM waybills WHERE waybill_number = 'UMY-000004')
 ORDER BY h.history_id;

-- Q7: Public tracking view for UMY-000001, status only and no personal details (FR-22)
SELECT waybill_number, status, history_status, changed_at
  FROM v_public_tracking
 WHERE waybill_number = 'UMY-000001'
 ORDER BY changed_at;

-- Q8: Parcels assigned to each driver with their status (FR-15)
SELECT d.driver_id, d.driver_name, w.waybill_number, w.current_status
  FROM drivers d
  JOIN waybills w ON w.driver_id = d.driver_id
 ORDER BY d.driver_id, w.waybill_id;

-- Q9: Parcels with two failed delivery attempts (BR-07)
SELECT w.waybill_number, COUNT(*) AS failed_attempts, w.current_status
  FROM waybills w
  JOIN status_history h ON h.waybill_id = w.waybill_id
 WHERE h.new_status = 'FAILED_ATTEMPT'
 GROUP BY w.waybill_id, w.waybill_number, w.current_status
HAVING COUNT(*) >= 2;

-- Q10: Waybills older than five years whose personal details can be anonymised (UP-01)
SELECT w.waybill_number, w.created_at, r.recipient_id
  FROM waybills w
  JOIN recipients r ON r.recipient_id = w.recipient_id
 WHERE w.created_at < date('now', '-5 years')
   AND r.anonymised_at IS NULL;
