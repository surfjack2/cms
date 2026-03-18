# FINAL v9 INSTALL & TEST GUIDE

1. unzip cert_assessment_app_v9_final.zip
2. cd cert_assessment_app_v9_final
3. pip install -r requirements.txt
- after venv activated > 'source venv/bin/activate'
4. uvicorn app:app --reload

## Test Flow

1. Manually insert admin user into DB or extend auth router
2. Obtain JWT token
3. Use Bearer token in Swagger
4. POST /entities
5. PUT /entities/{id}
6. Inspect audit_logs table:

sqlite3 app.db
SELECT * FROM audit_logs;

You will see:
- before_data
- after_data
- diff_data
