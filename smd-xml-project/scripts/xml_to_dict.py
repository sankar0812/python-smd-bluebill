import xml.etree.ElementTree as ET

def xml_to_dict(element):
    """Recursively convert XML element to dictionary"""
    data_dict = {}
    
    if list(element):
        children = {}
        for child in element:
            child_dict = xml_to_dict(child)
            tag = child.tag
            # Handle multiple children with same tag
            if tag in children:
                if not isinstance(children[tag], list):
                    children[tag] = [children[tag]]
                children[tag].append(child_dict[tag])
            else:
                children.update(child_dict)
        data_dict[element.tag] = children
    else:
        data_dict[element.tag] = element.text
    return data_dict

def parse_xml_file(file_path):
    """Parse XML file and return dictionary"""
    tree = ET.parse(file_path)
    root = tree.getroot()
    return xml_to_dict(root)
