import frappe


@frappe.whitelist(allow_guest=True)
def get_asset_total_downtime(from_date=None, to_date=None):
    # from_date = frappe.form_dict.get("from_date")
    # to_date = frappe.form_dict.get("to_date")

    # Validation
    if not from_date or not to_date:
        frappe.throw(_("Please provide both from_date and to_date"))

    data = frappe.db.sql("""
        SELECT
            COUNT(name) AS machines_under_downtime,
            ROUND(COALESCE(SUM(
                CASE WHEN repair_status='Completed' 
                     AND workflow_state IN ('Completed','Approved') 
                     AND docstatus=1 
                THEN downtime END
            ), 0), 2) AS total_downtime,
            COALESCE(COUNT(
                CASE WHEN repair_status='Completed' 
                     AND workflow_state IN ('Completed','Approved') 
                     AND docstatus=1 
                THEN 1 END
            ), 0) AS repaired_tickets
        FROM `tabAsset Repair`
        WHERE DATE(failure_date) BETWEEN %s AND %s
    """, (from_date, to_date), as_dict=True)

    return data[0] if data else {
        "machines_under_downtime": 0,
        "total_downtime": 0,
        "repaired_tickets": 0
    }    


@frappe.whitelist(allow_guest=True)
def mechanic_and_electrician_info():
    data = frappe.db.sql("""
        SELECT 
            -- Total and Online
            COUNT(CASE WHEN hr.role = 'Mechanic' THEN hr.parent END) AS total_mechanic,
            COUNT(CASE WHEN hr.role = 'Mechanic' THEN s.user END) AS online_mechanic,
            COUNT(CASE WHEN hr.role = 'Electrician' THEN hr.parent END) AS total_electrician,
            COUNT(CASE WHEN hr.role = 'Electrician' THEN s.user END) AS online_electrician,

            -- Busy - Mechanics
            COUNT(DISTINCT CASE 
                WHEN hr.role = 'Mechanic' AND ar.modified_by = hr.parent 
                     AND ar.workflow_state = 'In Progress' 
                THEN hr.parent END
            ) AS busy_mechanic,

            -- Busy - Electricians
            COUNT(DISTINCT CASE 
                WHEN hr.role = 'Electrician' AND ar.modified_by = hr.parent 
                     AND ar.workflow_state = 'In Progress' 
                THEN hr.parent END
            ) AS busy_electrician

        FROM `tabHas Role` hr
        LEFT JOIN `tabSessions` s
            ON s.user = hr.parent 
            AND TIMESTAMPDIFF(MINUTE, s.lastupdate, NOW()) <= 60
        LEFT JOIN `tabAsset Repair` ar
            ON ar.modified_by = hr.parent
            AND ar.workflow_state = 'In Progress'
        WHERE hr.role IN ('Mechanic', 'Electrician')
    """, as_dict=True)

    return data[0] if data else {
        "total_mechanic": 0,
        "online_mechanic": 0,
        "busy_mechanic": 0,
        "total_electrician": 0,
        "online_electrician": 0,
        "busy_electrician": 0
    }

