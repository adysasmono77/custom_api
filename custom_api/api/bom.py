import frappe
from frappe.utils import get_url
from custom_api.utils.response import make_response

@frappe.whitelist(allow_guest=True)
def get_bom_items(bom):
    """
    Ambil detail BOM + image dari Item master (full URL)
    Format JSON standar, pakai HTTP status code
    """

    if not bom:
        return make_response(message="Id bom harus diisi",http_status_code=404)

    try:
        bom_doc = frappe.get_doc("BOM", bom)
    except frappe.DoesNotExistError:
        return make_response(message=f"BOM {bom} tidak ditemukan", http_status_code=404)

    items = []
    for row in bom_doc.items:
        item = frappe.get_value(
            "Item",
            row.item_code,
            ["item_name", "image"],
            as_dict=True
        )

        image_url = None
        if item and item.image:
            image_url = item.image if item.image.startswith("http") else get_url(item.image)

        items.append({
            "item_code": row.item_code,
            "item_name": item.item_name if item else None,
            "qty": row.qty,
            "uom": row.uom,
            "image": image_url
        })

    return make_response(data=[{
        "bom" : bom_doc.name,
        "produk": bom_doc.item,
        "qty" : bom_doc.quantity,
        "items" : items 
    }])
  
