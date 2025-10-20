# # asset-dashboard.py
# import frappe
# from frappe import _

# @frappe.whitelist(allow_guest=True)
# def get_asset_total_downtime(from_date=None, to_date=None):
#     print("get_asset_total_downtime called")
#     if not from_date or not to_date:
#         frappe.throw(_("Please provide both from_date and to_date"))

#     data = frappe.db.sql("""
#         SELECT
#             COUNT(name) AS machines_under_downtime,
#             ROUND(COALESCE(SUM(
#                 CASE WHEN repair_status='Completed' 
#                      AND workflow_state IN ('Completed','Approved') 
#                      AND docstatus=1 
#                 THEN downtime END
#             ), 0), 2) AS total_downtime,
#             COALESCE(COUNT(
#                 CASE WHEN repair_status='Completed' 
#                      AND workflow_state IN ('Completed','Approved') 
#                      AND docstatus=1 
#                 THEN 1 END
#             ), 0) AS repaired_tickets
#         FROM `tabAsset Repair`
#         WHERE DATE(failure_date) BETWEEN %s AND %s
#     """, (from_date, to_date), as_dict=True)

#     return data[0] if data else {
#         "machines_under_downtime": 0,
#         "total_downtime": 0,
#         "repaired_tickets": 0
#     }


# @frappe.whitelist(allow_guest=True)
# def mechanic_and_electrician_info():
#     print("mechanic_and_electrician_info called")
#     data = frappe.db.sql("""
#         SELECT 
#             COUNT(CASE WHEN hr.role = 'Mechanic' THEN hr.parent END) AS total_mechanic,
#             COUNT(CASE WHEN hr.role = 'Mechanic' THEN s.user END) AS online_mechanic,
#             COUNT(CASE WHEN hr.role = 'Electrician' THEN hr.parent END) AS total_electrician,
#             COUNT(CASE WHEN hr.role = 'Electrician' THEN s.user END) AS online_electrician,

#             COUNT(DISTINCT CASE 
#                 WHEN hr.role = 'Mechanic' AND ar.modified_by = hr.parent 
#                      AND ar.workflow_state = 'In Progress' 
#                 THEN hr.parent END
#             ) AS busy_mechanic,

#             COUNT(DISTINCT CASE 
#                 WHEN hr.role = 'Electrician' AND ar.modified_by = hr.parent 
#                      AND ar.workflow_state = 'In Progress' 
#                 THEN hr.parent END
#             ) AS busy_electrician

#         FROM `tabHas Role` hr
#         LEFT JOIN `tabSessions` s
#             ON s.user = hr.parent 
#             AND TIMESTAMPDIFF(MINUTE, s.lastupdate, NOW()) <= 60
#         LEFT JOIN `tabAsset Repair` ar
#             ON ar.modified_by = hr.parent
#             AND ar.workflow_state = 'In Progress'
#         WHERE hr.role IN ('Mechanic', 'Electrician')
#     """, as_dict=True)

#     return data[0] if data else {
#         "total_mechanic": 0,
#         "online_mechanic": 0,
#         "busy_mechanic": 0,
#         "total_electrician": 0,
#         "online_electrician": 0,
#         "busy_electrician": 0
#     }


# @frappe.whitelist(allow_guest=True)
# def get_asset_repair_timings(from_date, to_date):
#     print("----------------------get_asset_repair_timings--------------------------------")
#     # Main metrics from Asset Repair workflow
#     data = frappe.db.sql("""
#         SELECT
#             ROUND(AVG(TIMESTAMPDIFF(MINUTE, new_request_time, in_progress_time)),0) AS avg_response_time_min,
#             ROUND(AVG(TIMESTAMPDIFF(MINUTE, in_progress_time, completed_time)),0) AS mean_time_to_repair_min,
#             ROUND(AVG(TIMESTAMPDIFF(MINUTE, completed_time, approved_time)),0) AS supervisor_approval_time_min
#         FROM (
#             SELECT
#                 ar.name AS asset_repair,
#                 MIN(CASE WHEN JSON_EXTRACT(v.data, '$.workflow_state') = 'New Request' THEN v.creation END) AS new_request_time,
#                 MIN(CASE WHEN JSON_EXTRACT(v.data, '$.workflow_state') = 'In Progress' THEN v.creation END) AS in_progress_time,
#                 MIN(CASE WHEN JSON_EXTRACT(v.data, '$.workflow_state') = 'Completed' THEN v.creation END) AS completed_time,
#                 MIN(CASE WHEN JSON_EXTRACT(v.data, '$.workflow_state') = 'Approved' THEN v.creation END) AS approved_time
#             FROM `tabAsset Repair` ar
#             LEFT JOIN `tabVersion` v
#                 ON v.ref_doctype='Asset Repair' AND v.docname=ar.name
#             WHERE ar.docstatus=1
#               AND DATE(ar.creation) BETWEEN %s AND %s
#             GROUP BY ar.name
#         ) t
#     """, (from_date, to_date), as_dict=True)

#     metrics = data[0] if data else {
#         "avg_response_time_min": 0,
#         "mean_time_to_repair_min": 0,
#         "supervisor_approval_time_min": 0
#     }

#     # --- ZERO BREAKDOWN MACHINE RATE (ZBMR) ---
#     total_machines = frappe.db.count("Asset")
#     machines_with_breakdown = frappe.db.sql("""
#         SELECT COUNT(DISTINCT asset) FROM `tabAsset Repair`
#         WHERE DATE(creation) BETWEEN %s AND %s AND docstatus=1
#     """, (from_date, to_date))[0][0]

#     zero_breakdown_machines = total_machines - machines_with_breakdown
#     zbmr = round((zero_breakdown_machines / total_machines) * 100, 2) if total_machines else 0

#     # --- MEAN TIME BETWEEN FAILURE (MTBF) ---
#     # Assume MTBF = total uptime (in minutes) / total failures
#     # For demo, uptime = total days * 24 * 60 * total machines
#     total_days = (frappe.utils.getdate(to_date) - frappe.utils.getdate(from_date)).days + 1
#     total_operating_minutes = total_days * 24 * 60 * total_machines
#     failures_count = machines_with_breakdown
#     mtbf_min = round(total_operating_minutes / failures_count, 0) if failures_count else 0

#     # --- Convert minutes to hours + mins ---
#     def fmt_time(mins):
#         if not mins:   # None or 0
#             return "0 hours 0 mins"
#         hours = int(mins) // 60
#         minutes = int(mins) % 60
#         return f"{hours} hours {minutes} mins"

#     # Add formatted results
#     metrics.update({
#         "avg_response_time": fmt_time(metrics["avg_response_time_min"]),
#         "mean_time_to_repair": fmt_time(metrics["mean_time_to_repair_min"]),
#         "supervisor_approval_time": fmt_time(metrics["supervisor_approval_time_min"]),
#         "zbmr": f"{zbmr}%",
#         "mtbf": fmt_time(mtbf_min)
#     })

#     return metrics



# @frappe.whitelist(allow_guest=True)
# def get_asset_repair_ticket_summary(from_date, to_date):
#     # total tickets
#     total_tickets = frappe.db.count("Asset Repair", {
#         "docstatus": 1,
#         "creation": ["between", [from_date, to_date]]
#     })

#     # count status wise
#     status_counts = frappe.db.sql("""
#         SELECT workflow_state, COUNT(*) as count
#         FROM `tabAsset Repair`
#         WHERE docstatus=1
#         AND DATE(creation) BETWEEN %s AND %s
#         GROUP BY workflow_state
#     """, (from_date, to_date), as_dict=True)

#     summary = {
#         "TOTAL_BREAKDOWN_TICKETS": total_tickets,
#         "NOT_STARTED": 0,
#         "IN_REPAIR": 0,
#         "PENDING_APPROVAL": 0,
#         "REPAIRED": 0
#     }

#     # count mapping
#     for row in status_counts:
#         state = row.workflow_state
#         cnt = row.count
#         if state == "New Request":
#             summary["NOT_STARTED"] = f"{cnt} ({round(cnt/total_tickets*100) if total_tickets else 0}%)"
#         elif state == "In Progress":
#             summary["IN_REPAIR"] = f"{cnt} ({round(cnt/total_tickets*100) if total_tickets else 0}%)"
#         elif state == "Completed":
#             summary["PENDING_APPROVAL"] = f"{cnt} ({round(cnt/total_tickets*100) if total_tickets else 0}%)"
#         elif state == "Approved":
#             summary["REPAIRED"] = f"{cnt} ({round(cnt/total_tickets*100) if total_tickets else 0}%)"

#     return summary


# @frappe.whitelist()
# def get_maintenance_ticket_summary(from_date=None, to_date=None):

#     conditions = ""
#     if from_date and to_date:
#         conditions = f"AND schedule_date BETWEEN '{from_date}' AND '{to_date}'"

#     total = frappe.db.count("Maintenance Schedule", filters={
#         "docstatus": 1
#     })

#     overdue = frappe.db.sql("""
#         SELECT COUNT(name) FROM `tabMaintenance Schedule`
#         WHERE docstatus = 1
#         AND schedule_date < CURDATE()
#         AND status != 'Completed'
#         {conditions}
#     """.format(conditions=conditions))[0][0]

#     in_progress = frappe.db.count("Maintenance Schedule", filters={
#         "docstatus": 1,
#         "status": "Work In Progress"
#     })

#     completed = frappe.db.count("Maintenance Schedule", filters={
#         "docstatus": 1,
#         "status": "Completed"
#     })

#     # PMP = Preventive Maintenance Plan count
#     pmp = frappe.db.count("Maintenance Schedule", filters={
#         "docstatus": 1,
#         "maintenance_type": "Preventive Maintenance"
#     })

#     return {
#         "total": total or 0,
#         "overdue": overdue or 0,
#         "in_progress": in_progress or 0,
#         "completed": completed or 0,
#         "pmp": pmp or 0
#     }
