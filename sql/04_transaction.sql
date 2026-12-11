-- Day 4 transaction: approving an application atomically (Scenario A commits app #4, Scenario B rolls back app #5).
-- Three steps must succeed together: (1) record decision, (2) update application status,
-- (3) add the new EMI to the customer's existing_emi so future FOIR checks see it.

-- ===== Scenario A: COMMIT (everything valid) =====
BEGIN TRANSACTION;
  INSERT INTO loan_decisions (app_id, officer_id, decision, interest_rate, reason)
  VALUES (4, 2, 'APPROVED', 12.53, 'All checks passed');
  UPDATE loan_applications SET status = 'APPROVED' WHERE app_id = 4;
  UPDATE customers SET existing_emi = existing_emi + 4732 WHERE customer_id = 4;
COMMIT;

-- ===== Scenario B: ROLLBACK (second step fails a business check) =====
BEGIN TRANSACTION;
  INSERT INTO loan_decisions (app_id, officer_id, decision, interest_rate, reason)
  VALUES (5, 2, 'APPROVED', 9.07, 'Manual approval attempt');
  UPDATE loan_applications SET status = 'APPROVED' WHERE app_id = 5;
  -- Business check: customer 5 is 58, loan ends after 65 -> policy violation detected
  --   SELECT age + 180/12 FROM customers WHERE customer_id = 5;   -> 73 > 65
ROLLBACK;   -- decision row AND status change are both undone

-- Verify: app 4 is APPROVED (committed), app 5 is still PENDING with no decision row (rolled back)
SELECT a.app_id, a.status, (SELECT COUNT(*) FROM loan_decisions d WHERE d.app_id = a.app_id) AS decision_rows
FROM loan_applications a WHERE a.app_id IN (4,5);
