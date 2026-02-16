# from config.hsn_rules import DOMAIN_MAP,GST_MAP,GST_REASON_MAP

# def get_domain(hsn_code):
#     return DOMAIN_MAP.get(hsn_code[:2], "General Goods")

# def get_gst_rate(hsn_code):
#     return GST_MAP.get(hsn_code[:2], 18)

# def predict_gst(hsn_code, product_name):
#     domain = get_domain(hsn_code)
#     gst_rate = get_gst_rate(hsn_code)

#     return {
#         "hsn_code": hsn_code,
#         "product_name": product_name,
#         "domain": domain,
#         "gst_rate": gst_rate
#     }




# from config.hsn_rules import DOMAIN_MAP, GST_MAP, GST_REASON_MAP


# def predict_gst(hsn_code, product_name):
#     prefix = hsn_code[:2]

#     domain = DOMAIN_MAP.get(prefix, "General Goods")
#     gst_rate = GST_MAP.get(prefix, 18)
#     reason = GST_REASON_MAP.get(
#         prefix,
#         "Standard GST rate applied as per government norms."
#     )


#     return {
#         "hsn_code": hsn_code,
#         "product_name": product_name,
#         "domain": domain,
#         "gst_rate": gst_rate,
#         "reason": reason
#     }

from config.hsn_rules import DOMAIN_MAP, GST_MAP, GST_REASON_MAP


def predict_gst(hsn_code, product_name):
    prefix = hsn_code[:2]   # Extract HSN Chapter

    domain = DOMAIN_MAP.get(prefix, "General Goods")
    gst_rate = GST_MAP.get(prefix, 18)
    reason = GST_REASON_MAP.get(
        prefix,
        "Standard GST rate applied as per government norms."
    )

    return {
        "hsn_code": hsn_code,
        "product_name": product_name,
        "domain": domain,
        "gst_rate": gst_rate,
        "reason": reason
    }


