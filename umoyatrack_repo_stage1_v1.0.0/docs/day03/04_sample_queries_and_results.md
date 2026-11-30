# Sample SQL Queries and Results: UmoyaTrack

The queries are in `db/queries.sql`. The results below were produced by running them against the database built from `schema.sql` and `seed.sql`. They agree with the hand-calculated values in the requirements specification (section 7).

Images of the same output: `evidence_02_waybills_and_summary.png`, `evidence_03_revenue_and_history.png` and `evidence_04_tracking_and_failed_attempts.png`.

## Q1: Customers and their contact details

```sql
SELECT customer_id, company_name, contact_person, town
  FROM customers
 ORDER BY customer_id;
```

Result (5 rows):

```
customer_id | company_name                 | contact_person | town            
------------+------------------------------+----------------+-----------------
C001        | Siyakhula Pharmacy Supplies  | Nomvula Cele   | Pinetown        
C002        | Ocean View Books             | Rajesh Naidoo  | Umhlanga        
C003        | Mkhize Auto Spares           | Sabelo Mkhize  | Pietermaritzburg
C004        | Thekwini Craft Collective    | Fatima Moosa   | Durban          
C005        | Amajuba Medical Distributors | Johan Botha    | Newcastle       
```

## Q2: Waybill list with customer, route, weight, fee and current status

```sql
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
```

Result (12 rows):

```
waybill    | customer                     | destination      | zone     | service | kg   | band | fee_rand | status            
-----------+------------------------------+------------------+----------+---------+------+------+----------+-------------------
UMY-000001 | Siyakhula Pharmacy Supplies  | Durban CBD       | LOCAL    | ECONOMY | 1.5  | A    | 74.75    | DELIVERED         
UMY-000002 | Siyakhula Pharmacy Supplies  | Pietermaritzburg | REGIONAL | EXPRESS | 2.0  | A    | 152.95   | FAILED_ATTEMPT    
UMY-000003 | Ocean View Books             | Johannesburg     | NATIONAL | ECONOMY | 5.0  | B    | 218.50   | IN_TRANSIT        
UMY-000004 | Ocean View Books             | Umhlanga         | LOCAL    | ECONOMY | 7.2  | C    | 138.00   | RETURNED_TO_SENDER
UMY-000005 | Mkhize Auto Spares           | Richards Bay     | REGIONAL | ECONOMY | 10.0 | C    | 201.25   | DELIVERED         
UMY-000006 | Mkhize Auto Spares           | Cape Town        | NATIONAL | EXPRESS | 12.5 | D    | 619.85   | COLLECTED         
UMY-000007 | Thekwini Craft Collective    | Westville        | LOCAL    | EXPRESS | 0.8  | A    | 104.65   | DELIVERED         
UMY-000008 | Thekwini Craft Collective    | Gqeberha         | NATIONAL | ECONOMY | 20.0 | D    | 442.75   | OUT_FOR_DELIVERY  
UMY-000009 | Amajuba Medical Distributors | Newcastle        | REGIONAL | ECONOMY | 3.4  | B    | 143.75   | DELIVERED         
UMY-000010 | Ocean View Books             | Durban North     | LOCAL    | EXPRESS | 4.0  | B    | 136.85   | REGISTERED        
UMY-000011 | Siyakhula Pharmacy Supplies  | Amanzimtoti      | LOCAL    | ECONOMY | 18.0 | D    | 207.00   | DELIVERED         
UMY-000012 | Amajuba Medical Distributors | Bloemfontein     | NATIONAL | EXPRESS | 30.0 | E    | 837.20   | REGISTERED        
```

## Q3: Status summary, number of parcels in each status (FR-24)

```sql
SELECT s.status_code AS status,
       COUNT(w.waybill_id) AS parcels
  FROM statuses s
  LEFT JOIN waybills w ON w.current_status = s.status_code
 GROUP BY s.status_code, s.sort_order
 ORDER BY s.sort_order;
```

Result (7 rows):

```
status             | parcels
-------------------+--------
REGISTERED         | 2      
COLLECTED          | 1      
IN_TRANSIT         | 1      
OUT_FOR_DELIVERY   | 1      
FAILED_ATTEMPT     | 1      
DELIVERED          | 5      
RETURNED_TO_SENDER | 1      
```

Matches AC-07.1: DELIVERED 5, REGISTERED 2 and one each of the other statuses (total 12).

## Q4: Revenue per customer for November 2026 (FR-25)

```sql
SELECT customer_id, company_name, waybill_count, printf('%.2f', revenue_rand) AS revenue_rand
  FROM v_revenue_by_customer_month
 WHERE month = '2026-11'
 ORDER BY customer_id;
```

Result (5 rows):

```
customer_id | company_name                 | waybill_count | revenue_rand
------------+------------------------------+---------------+-------------
C001        | Siyakhula Pharmacy Supplies  | 3             | 434.70      
C002        | Ocean View Books             | 3             | 493.35      
C003        | Mkhize Auto Spares           | 2             | 821.10      
C004        | Thekwini Craft Collective    | 2             | 547.40      
C005        | Amajuba Medical Distributors | 2             | 980.95      
```

Matches the expected revenue per customer in the specification.

## Q5: Grand total revenue for November 2026

```sql
SELECT printf('%.2f', SUM(fee_cents) / 100.0) AS total_rand,
       COUNT(*) AS waybills
  FROM waybills
 WHERE substr(created_at, 1, 7) = '2026-11';
```

Result (1 rows):

```
total_rand | waybills
-----------+---------
3277.50    | 12      
```

Matches the expected grand total of R3,277.50.

## Q6: Full status history of waybill UMY-000004 (S04, returned to sender)

```sql
SELECT h.history_id AS id,
       COALESCE(h.old_status, '-') AS old_status,
       h.new_status,
       COALESCE(u.username, 'system') AS changed_by,
       h.changed_at
  FROM status_history h
  LEFT JOIN users u ON u.user_id = h.changed_by
 WHERE h.waybill_id = (SELECT waybill_id FROM waybills WHERE waybill_number = 'UMY-000004')
 ORDER BY h.history_id;
```

Result (8 rows):

```
id | old_status       | new_status         | changed_by | changed_at         
---+------------------+--------------------+------------+--------------------
14 | -                | REGISTERED         | clerk01    | 2026-11-02 09:20:00
15 | REGISTERED       | COLLECTED          | driver_d01 | 2026-11-02 10:35:00
16 | COLLECTED        | IN_TRANSIT         | driver_d01 | 2026-11-02 11:50:00
17 | IN_TRANSIT       | OUT_FOR_DELIVERY   | driver_d01 | 2026-11-02 13:05:00
18 | OUT_FOR_DELIVERY | FAILED_ATTEMPT     | driver_d01 | 2026-11-02 14:20:00
19 | FAILED_ATTEMPT   | OUT_FOR_DELIVERY   | driver_d01 | 2026-11-02 15:35:00
20 | OUT_FOR_DELIVERY | FAILED_ATTEMPT     | driver_d01 | 2026-11-02 16:50:00
21 | FAILED_ATTEMPT   | RETURNED_TO_SENDER | system     | 2026-11-02 16:51:00
```

Shows the two failed attempts and the automatic RETURNED_TO_SENDER row made by the system (BR-07).

## Q7: Public tracking view for UMY-000001, status only and no personal details (FR-22)

```sql
SELECT waybill_number, status, history_status, changed_at
  FROM v_public_tracking
 WHERE waybill_number = 'UMY-000001'
 ORDER BY changed_at;
```

Result (5 rows):

```
waybill_number | status    | history_status   | changed_at         
---------------+-----------+------------------+--------------------
UMY-000001     | DELIVERED | REGISTERED       | 2026-11-02 08:20:00
UMY-000001     | DELIVERED | COLLECTED        | 2026-11-02 09:35:00
UMY-000001     | DELIVERED | IN_TRANSIT       | 2026-11-02 10:50:00
UMY-000001     | DELIVERED | OUT_FOR_DELIVERY | 2026-11-02 12:05:00
UMY-000001     | DELIVERED | DELIVERED        | 2026-11-02 13:20:00
```

Only the waybill number, status and times are shown: no names, phones or addresses (FR-22).

## Q8: Parcels assigned to each driver with their status (FR-15)

```sql
SELECT d.driver_id, d.driver_name, w.waybill_number, w.current_status
  FROM drivers d
  JOIN waybills w ON w.driver_id = d.driver_id
 ORDER BY d.driver_id, w.waybill_id;
```

Result (10 rows):

```
driver_id | driver_name     | waybill_number | current_status    
----------+-----------------+----------------+-------------------
D01       | Bongani Dlamini | UMY-000001     | DELIVERED         
D01       | Bongani Dlamini | UMY-000004     | RETURNED_TO_SENDER
D01       | Bongani Dlamini | UMY-000007     | DELIVERED         
D01       | Bongani Dlamini | UMY-000011     | DELIVERED         
D02       | Kevin Pillay    | UMY-000002     | FAILED_ATTEMPT    
D02       | Kevin Pillay    | UMY-000005     | DELIVERED         
D02       | Kevin Pillay    | UMY-000009     | DELIVERED         
D03       | Zanele Khumalo  | UMY-000003     | IN_TRANSIT        
D03       | Zanele Khumalo  | UMY-000006     | COLLECTED         
D03       | Zanele Khumalo  | UMY-000008     | OUT_FOR_DELIVERY  
```

## Q9: Parcels with two failed delivery attempts (BR-07)

```sql
SELECT w.waybill_number, COUNT(*) AS failed_attempts, w.current_status
  FROM waybills w
  JOIN status_history h ON h.waybill_id = w.waybill_id
 WHERE h.new_status = 'FAILED_ATTEMPT'
 GROUP BY w.waybill_id, w.waybill_number, w.current_status
HAVING COUNT(*) >= 2;
```

Result (1 rows):

```
waybill_number | failed_attempts | current_status    
---------------+-----------------+-------------------
UMY-000004     | 2               | RETURNED_TO_SENDER
```

Only S04 failed twice, and it is RETURNED_TO_SENDER.

## Q10: Waybills older than five years whose personal details can be anonymised (UP-01)

```sql
SELECT w.waybill_number, w.created_at, r.recipient_id
  FROM waybills w
  JOIN recipients r ON r.recipient_id = w.recipient_id
 WHERE w.created_at < date('now', '-5 years')
   AND r.anonymised_at IS NULL;
```

Result (0 rows):

```
waybill_number | created_at | recipient_id
---------------+------------+-------------
(no rows)
```

No rows: no waybill is older than five years yet.
