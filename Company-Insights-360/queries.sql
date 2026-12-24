-- name: headline
SELECT (SELECT COUNT(*) FROM employees) AS employees,
       (SELECT ROUND(100.0 * AVG(left_company = 'Yes'), 1) FROM employees) AS attrition_pct,
       (SELECT COUNT(*) FROM sales) AS sales_count,
       (SELECT ROUND(SUM(amount)) FROM sales) AS total_sales;

-- name: by_department
SELECT department,
       COUNT(*) AS employees,
       ROUND(AVG(annual_salary)) AS avg_salary,
       ROUND(100.0 * AVG(left_company = 'Yes'), 1) AS attrition_pct
FROM employees
GROUP BY department
ORDER BY employees DESC;

-- name: sales_by_region
SELECT e.region, COUNT(*) AS sales_count, ROUND(SUM(s.amount)) AS total_sales
FROM sales s
JOIN employees e USING (employee_id)
GROUP BY e.region
ORDER BY total_sales DESC;

-- name: sales_by_month
SELECT substr(date, 1, 7) AS month, ROUND(SUM(amount)) AS total_sales
FROM sales
GROUP BY month
ORDER BY month;
