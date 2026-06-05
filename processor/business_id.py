import hashlib

def generate_business_id(place_id, name, postcode):

    text = f"{place_id}{name}{postcode}"

    return hashlib.md5(text.encode()).hexdigest()