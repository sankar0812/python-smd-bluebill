import xml.etree.ElementTree as ET

def parse_order_xml(file_path):
    """Parse XML file and return dict"""
    tree = ET.parse(file_path)
    root = tree.getroot()

    order = {
        "order_id": root.find("OrderID").text,
        "customer": {
            "name": root.find("Customer/Name").text,
            "email": root.find("Customer/Email").text
        },
        "items": [],
        "order_date": root.find("OrderDate").text
    }

    for item in root.findall("Items/Item"):
        order["items"].append({
            "product_id": item.find("ProductID").text,
            "quantity": int(item.find("Quantity").text),
            "price": float(item.find("Price").text)
        })

    return order
