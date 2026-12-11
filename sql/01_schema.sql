-- Loan Approval Engine : Day 4 schema (3NF). Dialect: SQLite (MySQL notes at the bottom of README).
PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS loan_decisions;
DROP TABLE IF EXISTS loan_applications;
DROP TABLE IF EXISTS officers;
DROP TABLE IF EXISTS loan_products;
DROP TABLE IF EXISTS customers;

-- 1. Customers: every non-key column depends only on customer_id
CREATE TABLE customers (
    customer_id     INTEGER PRIMARY KEY,
    name            TEXT    NOT NULL,
    age             INTEGER NOT NULL CHECK (age >= 18),
    monthly_income  REAL    NOT NULL CHECK (monthly_income > 0),
    credit_score    INTEGER NOT NULL CHECK (credit_score BETWEEN 300 AND 900),
    existing_emi    REAL    NOT NULL DEFAULT 0 CHECK (existing_emi >= 0)
);

-- 2. Loan products: base rate lives here (not repeated per application) -> removes transitive dependency
CREATE TABLE loan_products (
    product_id        INTEGER PRIMARY KEY,
    type_name         TEXT NOT NULL UNIQUE,
    base_rate         REAL NOT NULL,
    max_tenure_months INTEGER NOT NULL
);

-- 3. Officers who take decisions
CREATE TABLE officers (
    officer_id INTEGER PRIMARY KEY,
    name       TEXT NOT NULL,
    branch     TEXT NOT NULL
);

-- 4. Applications
CREATE TABLE loan_applications (
    app_id        INTEGER PRIMARY KEY,
    customer_id   INTEGER NOT NULL REFERENCES customers(customer_id),
    product_id    INTEGER NOT NULL REFERENCES loan_products(product_id),
    amount        REAL    NOT NULL CHECK (amount > 0),
    tenure_months INTEGER NOT NULL CHECK (tenure_months > 0),
    risk_score    REAL    NOT NULL,
    status        TEXT    NOT NULL DEFAULT 'PENDING' CHECK (status IN ('PENDING','APPROVED','REJECTED')),
    applied_on    TEXT    NOT NULL DEFAULT (date('now'))
);

-- 5. Decisions (1 application -> at most 1 decision)
CREATE TABLE loan_decisions (
    decision_id   INTEGER PRIMARY KEY,
    app_id        INTEGER NOT NULL UNIQUE REFERENCES loan_applications(app_id),
    officer_id    INTEGER NOT NULL REFERENCES officers(officer_id),
    decision      TEXT    NOT NULL CHECK (decision IN ('APPROVED','REJECTED')),
    interest_rate REAL,
    reason        TEXT    NOT NULL,
    decided_on    TEXT    NOT NULL DEFAULT (date('now'))
);

CREATE INDEX idx_app_customer ON loan_applications(customer_id);
CREATE INDEX idx_app_status   ON loan_applications(status);
