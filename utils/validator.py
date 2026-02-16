def validate_hsn(hsn):
    return hsn.isdigit() and len(hsn) >= 4

def validate_product(product):
    return len(product.strip()) > 2
