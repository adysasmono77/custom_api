import frappe

def make_response(data=None, message="success", http_status_code=200):
    frappe.local.response["http_status_code"] = http_status_code
    frappe.response["message"] = message
    frappe.response["data"] = data if data is not None else []