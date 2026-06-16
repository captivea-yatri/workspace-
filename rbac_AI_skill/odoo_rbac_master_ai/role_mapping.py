"""Mapping from Odoo group XML IDs to logical business role names.

The keys are the XML IDs of groups defined in Odoo (e.g., "team_director_role").
The values are the role identifiers used in the master RBAC matrix (e.g., "TEAM_DIRECTOR").
If a user belongs to multiple groups, the script will collect all matching roles.
"""

ROLE_MAP = {
    # Core roles – these XML IDs must exist in the Odoo instance (or be created by custom modules).
    "team_director_role": "TEAM_DIRECTOR",
    "team_manager_role": "TEAM_MANAGER",
    "operation_role": "OPERATION",
    "office_manager_role": "OFFICE_MANAGER",
    "hr_role": "HR",
    "cfo_role": "CFO",
    "vp_of_marketing_role": "VP_OF_MARKETING",
    "president_role": "PRESIDENT",
    "vp_of_quality_and_knowledge_role": "VP_OF_QUALITY_AND_KNOWLEDGE",
    "ceo_role": "CEO",
    "vp_of_sales_role": "VP_OF_SALES",
    "cash_flow_manager_role": "CASH_FLOW_MANAGER",
    "budget_manager_role": "BUDGET_MANAGER",
    "legal_role": "LEGAL",
    "administrative_role": "ADMINISTRATIVE",
    "recruiter_role": "RECRUITER",
    "sales_cold_role": "SALES_COLD",
    "sales_hot_role": "SALES_HOT",
    "webmaster_role": "WEBMASTER",
    "customer_referencer_role": "CUSTOMER_REFERENCER",
    "community_manager_role": "COMMUNITY_MANAGER",
    "email_manager_role": "EMAIL_MANAGER",
    "marketing_manager_role": "MARKETING_MANAGER",
    "it_person_role": "IT_PERSON",
    # Add more mappings as needed.
}
