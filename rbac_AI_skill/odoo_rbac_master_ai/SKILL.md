# Odoo RBAC Master AI Skill

**Purpose**: Fully validate, audit, and report on a user’s access rights in an Odoo ERP instance according to the comprehensive RBAC matrix defined in the *ODOO ERP RBAC MASTER AI TRAINING PROMPT*.

**Workflow**
1. **Authenticate** – Use the supplied Odoo URL, database, username, and password to obtain a session cookie.
2. **Detect Roles** – Create a temporary `role.audit` record (provided by the `role_audit` module) for the authenticated user and call its `get_roles` method to retrieve the list of Odoo group XML IDs.
3. **Map Groups to Business Roles** – The skill contains a hard‑coded mapping table that translates Odoo groups (e.g., `team_director_role`) to the logical business role names used in the master matrix (e.g., `TEAM_DIRECTOR`).
4. **Select Test Suite(s)** – Based on the resolved role(s), pick the corresponding Python test suite script(s) that exist in the workspace (e.g., `team_director_test_suite.py`, `hybrid_user_test_suite.py`). Multiple suites are executed sequentially when a user holds several roles.
5. **Execute Test Suites** – Run each suite via a subprocess (`python3 <script>`). The suites perform the positive/negative CRUD, UI, RPC, and concurrency checks defined for their role.
6. **Collect Results** – Each suite outputs a JSON structure. Merge them into a single consolidated report.
7. **Render Final Report** – Produce the report using the *REQUIRED OUTPUT FORMAT* from the master prompt (User, Role, Company, …, MODULE ACCESS SUMMARY, SECURITY FINDINGS, TEST SCENARIOS, FINAL SECURITY STATUS).
8. **Cleanup** – Delete the temporary `role.audit` record to avoid clutter.

**Inputs** (provided by the caller)
- `odoo_url`
- `odoo_db`
- `odoo_user`
- `odoo_password`

**Outputs**
- A formatted security audit report (plain text) printed to STDOUT, suitable for copy‑paste back to the user.

**Safety Notes**
- The skill never performs write/delete actions beyond what the role‑specific test suites are allowed to do.
- All subprocess executions are bounded by a 2‑minute timeout.
- The skill runs only in the current session; no persistent state is stored beyond the temporary `role.audit` record.

---

**Implementation Details**
- The role‑to‑business‑role mapping resides in `odoo_rbac_master_ai/role_mapping.py`.
- A helper script `odoo_rbac_master_ai/run_audit.py` orchestrates the steps described