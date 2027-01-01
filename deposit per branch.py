SELECT
gl.co_code,
    d.branch_name,

    SUM(CASE 
            WHEN gl.business_date = '30-APR-26' 
            THEN gl.lcy_closing_balance 
            ELSE 0 
        END) AS deposit_as_of_april_30_2026,

    SUM(CASE 
            WHEN gl.business_date = '31-MAY-26' 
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
    d.branch_name;	