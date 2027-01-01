import pandas as pd
from sqlalchemy import create_engine

# 1. Connect to Oracle Database
username = "YOUR_USERNAME"
password = "YOUR_PASSWORD"
host = "YOUR_HOST"
port = "1521"
service_name = "YOUR_SERVICE_NAME"

engine = create_engine(
    f"oracle+oracledb://{username}:{password}@{host}:{port}/?service_name={service_name}"
)

# 2. Write SQL query
query = """
SELECT
    gl.co_code,
    d.branch_name,

    SUM(CASE
            WHEN gl.business_date = DATE '2026-04-30'
            THEN gl.lcy_closing_balance
            ELSE 0
        END) AS deposit_as_of_april_30_2026,

    SUM(CASE
            WHEN gl.business_date = DATE '2026-05-31'
            THEN gl.lcy_closing_balance
            ELSE 0
        END) AS deposit_as_of_may_31_2026

FROM TARGET.w_gl_bal_crb_f_all gl

JOIN TARGET.w_company_d d
    ON gl.co_code = d.branch_code

GROUP BY
    d.branch_name,
    gl.co_code

ORDER BY
    d.branch_name
"""

# 3. Execute SQL and retrieve data
df = pd.read_sql(query, engine)

# 4. Display results
print(df)

# 5. Export results to Excel
df.to_excel("Branch_Deposit_Comparison.xlsx", index=False)

# 6. Close connection
engine.dispose()

print("Report generated successfully!")
