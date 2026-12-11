INSERT INTO customers VALUES
 (1,'Asha',  29,  85000, 790,  8000),
 (2,'Ravi',  34,  40000, 610,  6000),
 (3,'Meera', 45, 120000, 720, 20000),
 (4,'Kiran', 22,  30000, 700,     0),
 (5,'Sunil', 58,  95000, 760,  5000),
 (6,'Divya', 31,  60000, 680, 25000);

INSERT INTO loan_products VALUES
 (1,'HOME',     8.5, 360),
 (2,'CAR',      9.5,  84),
 (3,'EDUCATION',9.0, 120),
 (4,'PERSONAL',12.0,  60);

INSERT INTO officers VALUES (1,'Officer Rao','Bengaluru'),(2,'Officer Nair','Chennai'),(3,'Officer Shah','Mumbai');

INSERT INTO loan_applications (app_id,customer_id,product_id,amount,tenure_months,risk_score,status,applied_on) VALUES
 (1,1,1,3000000,240,28.0,'APPROVED','2026-12-01'),
 (2,2,4, 300000, 48,42.9,'REJECTED','2026-12-02'),
 (3,3,2, 900000, 60,31.0,'APPROVED','2026-12-03'),
 (4,4,4, 100000, 24,26.3,'PENDING', '2026-12-04'),
 (5,5,1,3000000,180,28.5,'PENDING', '2026-12-05'),
 (6,6,2, 800000, 60,49.9,'REJECTED','2026-12-06'),
 (7,1,2, 500000, 48,25.0,'PENDING', '2026-12-07');

INSERT INTO loan_decisions (decision_id,app_id,officer_id,decision,interest_rate,reason,decided_on) VALUES
 (1,1,1,'APPROVED', 9.06,'All checks passed','2026-12-02'),
 (2,2,2,'REJECTED',12.86,'Credit score 610 < 650','2026-12-03'),
 (3,3,1,'APPROVED',10.12,'All checks passed','2026-12-04'),
 (4,6,3,'REJECTED',10.50,'FOIR 70% > 50%','2026-12-07');
