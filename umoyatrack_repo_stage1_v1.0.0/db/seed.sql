-- UmoyaTrack seed data
-- Reference data from the Umoya company pack, fictional recipient details (phone numbers
-- and addresses are invented), and the 12 sample waybills S01 to S12 with their status updates.
-- Fees are the Tariff Policy amounts in cents (including 15% VAT).
-- Users have no passwords here (password_hash = '!NOT_SET'): UP-03 forbids passwords in code.
-- Passwords are set later with the administration script.
-- Waybill numbers UMY-000001 to UMY-000012 are samples S01 to S12 in order.

PRAGMA foreign_keys = ON;
BEGIN TRANSACTION;

INSERT INTO zones (zone_code, description) VALUES
  ('LOCAL', 'Within eThekwini'),
  ('REGIONAL', 'Rest of KwaZulu-Natal'),
  ('NATIONAL', 'Outside KwaZulu-Natal');

INSERT INTO services (service_code, description) VALUES
  ('ECONOMY', 'Standard delivery'),
  ('EXPRESS', 'Priority delivery, base fee plus 40%');

INSERT INTO statuses (status_code, description, sort_order, is_final) VALUES
  ('REGISTERED', 'Waybill captured, not yet collected', 1, 0),
  ('COLLECTED', 'Driver has collected the parcel', 2, 0),
  ('IN_TRANSIT', 'Parcel is moving through the network', 3, 0),
  ('OUT_FOR_DELIVERY', 'Parcel is on the vehicle for delivery', 4, 0),
  ('FAILED_ATTEMPT', 'A delivery attempt failed', 5, 0),
  ('DELIVERED', 'Delivered to the recipient', 6, 1),
  ('RETURNED_TO_SENDER', 'Returned after the second failed attempt', 7, 1);

INSERT INTO customers (customer_id, company_name, contact_person, phone, town) VALUES
  ('C001', 'Siyakhula Pharmacy Supplies', 'Nomvula Cele', '031 555 0101', 'Pinetown'),
  ('C002', 'Ocean View Books', 'Rajesh Naidoo', '031 555 0102', 'Umhlanga'),
  ('C003', 'Mkhize Auto Spares', 'Sabelo Mkhize', '033 555 0103', 'Pietermaritzburg'),
  ('C004', 'Thekwini Craft Collective', 'Fatima Moosa', '031 555 0104', 'Durban'),
  ('C005', 'Amajuba Medical Distributors', 'Johan Botha', '034 555 0105', 'Newcastle');

INSERT INTO drivers (driver_id, driver_name, vehicle_reg, is_active) VALUES
  ('D01', 'Bongani Dlamini', 'ND 123-456', 1),
  ('D02', 'Kevin Pillay', 'ND 234-567', 1),
  ('D03', 'Zanele Khumalo', 'ND 345-678', 1);

INSERT INTO users (user_id, username, password_hash, full_name, role, driver_id, is_active, failed_logins, created_at) VALUES
  (1, 'admin', '!NOT_SET', 'Umoya Administrator', 'ADMIN', NULL, 1, 0, '2026-11-02 07:30:00'),
  (2, 'clerk01', '!NOT_SET', 'Clerk One', 'CLERK', NULL, 1, 0, '2026-11-02 07:30:00'),
  (3, 'driver_d01', '!NOT_SET', 'Bongani Dlamini', 'DRIVER', 'D01', 1, 0, '2026-11-02 07:30:00'),
  (4, 'driver_d02', '!NOT_SET', 'Kevin Pillay', 'DRIVER', 'D02', 1, 0, '2026-11-02 07:30:00'),
  (5, 'driver_d03', '!NOT_SET', 'Zanele Khumalo', 'DRIVER', 'D03', 1, 0, '2026-11-02 07:30:00');

INSERT INTO recipients (recipient_id, full_name, phone, address, anonymised_at) VALUES
  (1, 'Dr P. Govender', '031 555 0201', '12 Sample Street, Durban CBD', NULL),
  (2, 'M. Ndlovu', '031 555 0202', '8 Example Road, Pietermaritzburg', NULL),
  (3, 'L. Smith', '031 555 0203', '45 Test Avenue, Johannesburg', NULL),
  (4, 'A. Khan', '031 555 0204', '3 Demo Lane, Umhlanga', NULL),
  (5, 'T. Mthethwa', '031 555 0205', '27 Sample Drive, Richards Bay', NULL),
  (6, 'R. Jacobs', '031 555 0206', '91 Example Street, Cape Town', NULL),
  (7, 'N. Shezi', '031 555 0207', '6 Test Close, Westville', NULL),
  (8, 'C. Williams', '031 555 0208', '58 Demo Road, Gqeberha', NULL),
  (9, 'J. van der Merwe', '031 555 0209', '14 Sample Road, Newcastle', NULL),
  (10, 'S. Reddy', '031 555 0210', '19 Example Crescent, Durban North', NULL),
  (11, 'B. Mokoena', '031 555 0211', '33 Test Street, Amanzimtoti', NULL),
  (12, 'K. Molefe', '031 555 0212', '72 Demo Avenue, Bloemfontein', NULL);

INSERT INTO waybill_sequence (seq_name, last_value) VALUES ('WAYBILL', 12);

-- waybill_id, waybill_number, customer, recipient, driver, town, zone, service, kg, L, W, H, band, fee_cents, status, created_by, created_at
INSERT INTO waybills (waybill_id, waybill_number, customer_id, recipient_id, driver_id, destination_town, zone_code, service_code, actual_kg, length_cm, width_cm, height_cm, band_code, fee_cents, current_status, created_by, created_at) VALUES
  (1, 'UMY-000001', 'C001', 1, 'D01', 'Durban CBD', 'LOCAL', 'ECONOMY', 1.5, 30, 20, 10, 'A', 7475, 'REGISTERED', 2, '2026-11-02 08:20:00'),  -- S01
  (2, 'UMY-000002', 'C001', 2, 'D02', 'Pietermaritzburg', 'REGIONAL', 'EXPRESS', 2.0, 40, 30, 20, 'A', 15295, 'REGISTERED', 2, '2026-11-02 08:40:00'),  -- S02
  (3, 'UMY-000003', 'C002', 3, 'D03', 'Johannesburg', 'NATIONAL', 'ECONOMY', 5.0, 40, 40, 30, 'B', 21850, 'REGISTERED', 2, '2026-11-02 09:00:00'),  -- S03
  (4, 'UMY-000004', 'C002', 4, 'D01', 'Umhlanga', 'LOCAL', 'ECONOMY', 7.2, 50, 40, 30, 'C', 13800, 'REGISTERED', 2, '2026-11-02 09:20:00'),  -- S04
  (5, 'UMY-000005', 'C003', 5, 'D02', 'Richards Bay', 'REGIONAL', 'ECONOMY', 10.0, 60, 40, 40, 'C', 20125, 'REGISTERED', 2, '2026-11-02 09:40:00'),  -- S05
  (6, 'UMY-000006', 'C003', 6, 'D03', 'Cape Town', 'NATIONAL', 'EXPRESS', 12.5, 50, 50, 40, 'D', 61985, 'REGISTERED', 2, '2026-11-02 10:00:00'),  -- S06
  (7, 'UMY-000007', 'C004', 7, 'D01', 'Westville', 'LOCAL', 'EXPRESS', 0.8, 20, 15, 10, 'A', 10465, 'REGISTERED', 2, '2026-11-02 10:20:00'),  -- S07
  (8, 'UMY-000008', 'C004', 8, 'D03', 'Gqeberha', 'NATIONAL', 'ECONOMY', 20.0, 60, 50, 40, 'D', 44275, 'REGISTERED', 2, '2026-11-02 10:40:00'),  -- S08
  (9, 'UMY-000009', 'C005', 9, 'D02', 'Newcastle', 'REGIONAL', 'ECONOMY', 3.4, 30, 30, 20, 'B', 14375, 'REGISTERED', 2, '2026-11-02 11:00:00'),  -- S09
  (10, 'UMY-000010', 'C002', 10, NULL, 'Durban North', 'LOCAL', 'EXPRESS', 4.0, 35, 25, 15, 'B', 13685, 'REGISTERED', 2, '2026-11-02 11:20:00'),  -- S10
  (11, 'UMY-000011', 'C001', 11, 'D01', 'Amanzimtoti', 'LOCAL', 'ECONOMY', 18.0, 40, 40, 40, 'D', 20700, 'REGISTERED', 2, '2026-11-02 11:40:00'),  -- S11
  (12, 'UMY-000012', 'C005', 12, NULL, 'Bloemfontein', 'NATIONAL', 'EXPRESS', 30.0, 60, 50, 45, 'E', 83720, 'REGISTERED', 2, '2026-11-02 12:00:00');  -- S12

-- The trigger trg_history_updates_status sets waybills.current_status from these rows.
INSERT INTO status_history (waybill_id, old_status, new_status, changed_by, changed_at, note) VALUES
  (1, NULL, 'REGISTERED', 2, '2026-11-02 08:20:00', 'Waybill captured'),
  (1, 'REGISTERED', 'COLLECTED', 3, '2026-11-02 09:35:00', NULL),
  (1, 'COLLECTED', 'IN_TRANSIT', 3, '2026-11-02 10:50:00', NULL),
  (1, 'IN_TRANSIT', 'OUT_FOR_DELIVERY', 3, '2026-11-02 12:05:00', NULL),
  (1, 'OUT_FOR_DELIVERY', 'DELIVERED', 3, '2026-11-02 13:20:00', NULL),
  (2, NULL, 'REGISTERED', 2, '2026-11-02 08:40:00', 'Waybill captured'),
  (2, 'REGISTERED', 'COLLECTED', 4, '2026-11-02 09:55:00', NULL),
  (2, 'COLLECTED', 'IN_TRANSIT', 4, '2026-11-02 11:10:00', NULL),
  (2, 'IN_TRANSIT', 'OUT_FOR_DELIVERY', 4, '2026-11-02 12:25:00', NULL),
  (2, 'OUT_FOR_DELIVERY', 'FAILED_ATTEMPT', 4, '2026-11-02 13:40:00', NULL),
  (3, NULL, 'REGISTERED', 2, '2026-11-02 09:00:00', 'Waybill captured'),
  (3, 'REGISTERED', 'COLLECTED', 5, '2026-11-02 10:15:00', NULL),
  (3, 'COLLECTED', 'IN_TRANSIT', 5, '2026-11-02 11:30:00', NULL),
  (4, NULL, 'REGISTERED', 2, '2026-11-02 09:20:00', 'Waybill captured'),
  (4, 'REGISTERED', 'COLLECTED', 3, '2026-11-02 10:35:00', NULL),
  (4, 'COLLECTED', 'IN_TRANSIT', 3, '2026-11-02 11:50:00', NULL),
  (4, 'IN_TRANSIT', 'OUT_FOR_DELIVERY', 3, '2026-11-02 13:05:00', NULL),
  (4, 'OUT_FOR_DELIVERY', 'FAILED_ATTEMPT', 3, '2026-11-02 14:20:00', NULL),
  (4, 'FAILED_ATTEMPT', 'OUT_FOR_DELIVERY', 3, '2026-11-02 15:35:00', NULL),
  (4, 'OUT_FOR_DELIVERY', 'FAILED_ATTEMPT', 3, '2026-11-02 16:50:00', NULL),
  (4, 'FAILED_ATTEMPT', 'RETURNED_TO_SENDER', NULL, '2026-11-02 16:51:00', 'Second failed attempt: returned to sender (BR-07)'),
  (5, NULL, 'REGISTERED', 2, '2026-11-02 09:40:00', 'Waybill captured'),
  (5, 'REGISTERED', 'COLLECTED', 4, '2026-11-02 10:55:00', NULL),
  (5, 'COLLECTED', 'IN_TRANSIT', 4, '2026-11-02 12:10:00', NULL),
  (5, 'IN_TRANSIT', 'OUT_FOR_DELIVERY', 4, '2026-11-02 13:25:00', NULL),
  (5, 'OUT_FOR_DELIVERY', 'DELIVERED', 4, '2026-11-02 14:40:00', NULL),
  (6, NULL, 'REGISTERED', 2, '2026-11-02 10:00:00', 'Waybill captured'),
  (6, 'REGISTERED', 'COLLECTED', 5, '2026-11-02 11:15:00', NULL),
  (7, NULL, 'REGISTERED', 2, '2026-11-02 10:20:00', 'Waybill captured'),
  (7, 'REGISTERED', 'DELIVERED', 3, '2026-11-02 11:35:00', NULL),
  (8, NULL, 'REGISTERED', 2, '2026-11-02 10:40:00', 'Waybill captured'),
  (8, 'REGISTERED', 'COLLECTED', 5, '2026-11-02 11:55:00', NULL),
  (8, 'COLLECTED', 'IN_TRANSIT', 5, '2026-11-02 13:10:00', NULL),
  (8, 'IN_TRANSIT', 'OUT_FOR_DELIVERY', 5, '2026-11-02 14:25:00', NULL),
  (9, NULL, 'REGISTERED', 2, '2026-11-02 11:00:00', 'Waybill captured'),
  (9, 'REGISTERED', 'COLLECTED', 4, '2026-11-02 12:15:00', NULL),
  (9, 'COLLECTED', 'IN_TRANSIT', 4, '2026-11-02 13:30:00', NULL),
  (9, 'IN_TRANSIT', 'OUT_FOR_DELIVERY', 4, '2026-11-02 14:45:00', NULL),
  (9, 'OUT_FOR_DELIVERY', 'FAILED_ATTEMPT', 4, '2026-11-02 16:00:00', NULL),
  (9, 'FAILED_ATTEMPT', 'OUT_FOR_DELIVERY', 4, '2026-11-02 17:15:00', NULL),
  (9, 'OUT_FOR_DELIVERY', 'DELIVERED', 4, '2026-11-02 18:30:00', NULL),
  (10, NULL, 'REGISTERED', 2, '2026-11-02 11:20:00', 'Waybill captured'),
  (11, NULL, 'REGISTERED', 2, '2026-11-02 11:40:00', 'Waybill captured'),
  (11, 'REGISTERED', 'COLLECTED', 3, '2026-11-02 12:55:00', NULL),
  (11, 'COLLECTED', 'IN_TRANSIT', 3, '2026-11-02 14:10:00', NULL),
  (11, 'IN_TRANSIT', 'OUT_FOR_DELIVERY', 3, '2026-11-02 15:25:00', NULL),
  (11, 'OUT_FOR_DELIVERY', 'DELIVERED', 3, '2026-11-02 16:40:00', NULL),
  (12, NULL, 'REGISTERED', 2, '2026-11-02 12:00:00', 'Waybill captured');

COMMIT;
