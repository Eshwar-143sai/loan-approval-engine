-- Q1 (INNER JOIN x3): full application book with customer and product
SELECT a.app_id, c.name, p.type_name, a.amount, a.tenure_months, a.status
FROM loan_applications a
JOIN customers c     ON c.customer_id = a.customer_id
JOIN loan_products p ON p.product_id  = a.product_id
ORDER BY a.app_id;

-- Q2 (LEFT JOIN): every application with its decision, officer and reason (NULL while still pending)
SELECT a.app_id, c.name, a.status, o.name AS decided_by, d.interest_rate, d.reason
FROM loan_applications a
JOIN customers c          ON c.customer_id = a.customer_id
LEFT JOIN loan_decisions d ON d.app_id     = a.app_id
LEFT JOIN officers o       ON o.officer_id = d.officer_id
ORDER BY a.app_id;

-- Q3 (GROUP BY + JOIN): approval statistics per product
SELECT p.type_name,
       COUNT(*)                                             AS total_apps,
       SUM(a.status = 'APPROVED')                           AS approved,
       ROUND(100.0 * SUM(a.status = 'APPROVED') / COUNT(*), 1) AS approval_pct,
       ROUND(SUM(CASE WHEN a.status='APPROVED' THEN a.amount ELSE 0 END), 0) AS approved_amount
FROM loan_products p
JOIN loan_applications a ON a.product_id = p.product_id
GROUP BY p.type_name
ORDER BY approved_amount DESC;

-- Q4 (JOIN + HAVING): customers whose total requested amount is more than 10x their monthly income
SELECT c.name, c.monthly_income, SUM(a.amount) AS total_requested
FROM customers c
JOIN loan_applications a ON a.customer_id = c.customer_id
GROUP BY c.customer_id
HAVING SUM(a.amount) > 10 * c.monthly_income
ORDER BY total_requested DESC;

-- Q5 (JOIN + GROUP BY): officer workload and rejection rate
SELECT o.name, o.branch, COUNT(d.decision_id) AS decisions,
       SUM(d.decision = 'REJECTED') AS rejections
FROM officers o
LEFT JOIN loan_decisions d ON d.officer_id = o.officer_id
GROUP BY o.officer_id
ORDER BY decisions DESC;

-- Q6 (JOIN + subquery): PENDING applications safer than the average risk, review these first
SELECT a.app_id, c.name, a.amount, a.risk_score
FROM loan_applications a
JOIN customers c ON c.customer_id = a.customer_id
WHERE a.status = 'PENDING'
  AND a.risk_score < (SELECT AVG(risk_score) FROM loan_applications)
ORDER BY a.risk_score;

-- Q7 (JOIN + filter): data-quality check, approved loans whose customer has no EMI burden recorded
SELECT c.name, a.app_id
FROM customers c
JOIN loan_applications a ON a.customer_id = c.customer_id
WHERE a.status = 'APPROVED' AND c.existing_emi = 0;
