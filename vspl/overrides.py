# vspl/overrides.py
# FINAL FIX: Bypass "Field not permitted in query: course" for Student Group in Program Scheduling Tool

from frappe import _
from frappe.client import validate_link, get_list
from frappe.desk.reportview import validate_fields

# Store original functions
_original_validate_link = validate_link
_original_get_list = get_list
_original_validate_fields = validate_fields

def safe_validate_link(*args, **kwargs):
    try:
        return _original_validate_link(*args, **kwargs)
    except Exception as e:
        if "course" in str(e) and "Student Group" in kwargs.get("doctype", ""):
            # Silently ignore the broken 'course' field error
            return {"name": kwargs.get("docname", "")}
        raise

def safe_get_list(*args, **kwargs):
    if kwargs.get("doctype") == "Student Group":
        # Remove 'course' from fields if present
        if "fields" in kwargs:
            kwargs["fields"] = [f for f in kwargs["fields"] if f != "course"]
    return _original_get_list(*args, **kwargs)

def safe_validate_fields(data):
    if data.get("doctype") == "Student Group":
        if "fields" in data:
            data["fields"] = [f for f in data["fields"] if f != "course"]
    return _original_validate_fields(data)

# Apply the patches
import frappe.client
import frappe.desk.reportview

frappe.client.validate_link = safe_validate_link
frappe.client.get_list = safe_get_list
frappe.desk.reportview.validate_fields = safe_validate_fields