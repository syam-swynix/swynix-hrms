import frappe

__version__ = "1.0.0"
__title__ = "Swynix HRMS"
__description__ = "Custom HRMS solution by Swynix"

def refetch_resource(cache_key: str | list, user=None):
	frappe.publish_realtime(
		"hrms:refetch_resource",
		{"cache_key": cache_key},
		user=user or frappe.session.user,
		after_commit=True,
	)
