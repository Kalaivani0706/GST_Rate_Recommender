
DOMAIN_MAP = {
    "85": "Electronics",
    "84": "Machinery & Electronics",

    "04": "Dairy Products",
    "07": "Vegetables (Fresh)",
    "08": "Fruits & Nuts",
    "10": "Food Products",

    "61": "Textiles",
    "62": "Textiles",

    "71": "Jewellery",

    "94": "Furniture",
    "42": "Accessories",

    "30": "Drugs & Medicines",

    "21": "Desserts & Ice Creams"
}

# ================= GST RATE MAPPING =================
GST_MAP = {
    
    "85": 18,
    "84": 18,

    "04": 0,
    "07": 0,
    "08": 0,
    "10": 5,

    "61": 5,
    "62": 5,

    "71": 3,

    "94": 12,
    "42": 18,

    "30": 12,

    "21": 18
}

# ================= GST REASON MAPPING =================
GST_REASON_MAP = {
    "85": "Electronics are considered non-essential consumer goods and attract standard GST.",
    "84": "Industrial machinery is taxed at standard GST rate.",

    "04": "Milk and dairy essentials are exempted to support public welfare.",
    "07": "Fresh vegetables are GST-free to reduce food inflation.",
    "08": "Fresh fruits are exempted to encourage healthy consumption.",
    "10": "Food grains are taxed minimally as essential goods.",

    "61": "Basic clothing items are taxed at a concessional rate.",
    "62": "Readymade garments for mass consumption attract lower GST.",

    "71": "Lower GST is applied to regulate gold trade and affordability.",

    "94": "Furniture is a manufactured non-essential product.",
    "42": "Accessories fall under lifestyle and fashion products.",

    "30": "Medicines are taxed moderately to balance affordability and revenue.",

    "21": "Ice creams and desserts are treated as luxury food items."
}




# DOMAIN_MAP= {
#     "85": {
#         "domain": "Electronics",
#         "gst": 18,
#         "reason": "Electronics are taxed at 18% as they are non-essential goods with high value addition."
#     },
#     "84": {
#         "domain": "Electronics",
#         "gst": 18,
#         "reason": "Machinery and electronic equipment attract standard GST due to commercial usage."
#     },
#     "04": {
#         "domain": "Dairy Products",
#         "gst": 0,
#         "reason": "Dairy products are GST-exempt to keep essential nutrition affordable."
#     },
#     "10": {
#         "domain": "Food Products",
#         "gst": 5,
#         "reason": "Basic food products attract lower GST to ensure affordability."
#     },
#     "71": {
#         "domain": "Jewellery",
#         "gst": 3,
#         "reason": "Jewellery is taxed at a lower rate to support traditional industries."
#     },
#     "61": {
#         "domain": "Textiles",
#         "gst": 5,
#         "reason": "Lower GST is applied to promote the textile industry and employment."
#     },
#     "62": {
#         "domain": "Textiles",
#         "gst": 5,
#         "reason": "Garments attract reduced GST to encourage manufacturing and exports."
#     },
#     "94": {
#         "domain": "Furniture",
#         "gst": 18,
#         "reason": "Furniture is taxed at standard rate as it is considered a non-essential consumer good."
#     },
#     "42": {
#         "domain": "Accessories",
#         "gst": 18,
#         "reason": "Accessories attract higher GST due to their discretionary and lifestyle nature."
#     },
#     "30": {
#         "domain": "Drugs and Medicines",
#         "gst": 5,
#         "reason": "Medicines are taxed at lower GST to make healthcare affordable."
#     },
#     "17": {
#         "domain": "Desserts",
#         "gst": 18,
#         "reason": "Desserts attract higher GST as they are classified as luxury food items."
#     }
# }


# # ================================
# # GST PREDICTION FUNCTION
# # ================================

# def predict_gst(hsn_code, product_name):
#     hsn_prefix = hsn_code[:2]
#     product_lower = product_name.lower()

#     # Default values
#     domain = "General Goods"
#     gst_rate = 18
#     reason = "Standard GST applied based on general taxation policy."

#     # Fresh agricultural override
#     agri_keywords = ["potato", "onion", "tomato", "vegetable", "fresh", "raw"]

#     if hsn_prefix == "07" or any(word in product_lower for word in agri_keywords):
#         domain = "Vegetables (Fresh)"
#         gst_rate = 0
#         reason = "Fresh agricultural produce is GST-exempt to support farmers and consumers."
#     else:
#         rule = DOMAIN_MAP.get(hsn_prefix)
#         if rule:
#             domain = rule["domain"]
#             gst_rate = rule["gst"]
#             reason = rule["reason"]

#     return {
#         "hsn_code": hsn_code,
#         "product_name": product_name,
#         "domain": domain,
#         "gst_rate": gst_rate,
#         "reason": reason
#     }
