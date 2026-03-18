# 03_Database_Design

users:
- id
- username
- hashed_password
- role
- created_at

generic_entities:
- id
- name
- description
- created_at
- updated_at

audit_logs:
- id
- entity_name
- entity_id
- action
- before_data
- after_data
- diff_data
- role
- ip_address
- created_at

Policy: INSERT-only
