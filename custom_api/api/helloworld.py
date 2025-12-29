import frappe;

@frappe.whitelist()
def hello():
    return {
        "message" : "Hello World",
        "user" : frappe.session.user
    }