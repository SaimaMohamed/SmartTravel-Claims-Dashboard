CREATE DATABASE IntactTravelDB;
USE IntactTravelDB;

-- Create a table for Insurance Policies
CREATE TABLE Policies (
    policy_id INTEGER PRIMARY KEY,
    customer_name TEXT,
    plan_type TEXT, -- 'Basic', 'Silver', 'Gold'
    premium_amount DECIMAL(10,2),
    destination_region TEXT,
    start_date DATE
);

-- Create a table for Claims
CREATE TABLE Claims (
    claim_id INTEGER PRIMARY KEY,
    policy_id INTEGER,
    claim_amount DECIMAL(10,2),
    claim_status TEXT, -- 'Approved', 'Denied', 'Pending'
    claim_reason TEXT, -- 'Medical', 'Flight Delay', 'Lost Luggage'
    claim_date DATE,
    FOREIGN KEY (policy_id) REFERENCES Policies(policy_id)
);