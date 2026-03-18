# 02_System_Architecture

Client → FastAPI → SQLite

Authentication Flow:
Login → JWT Issued → Bearer Token → Role Validation

Audit Flow:
Entity Change → Capture Before → Apply Change → Compute Diff → Insert Audit Log
