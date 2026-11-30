def is_valid_email(email):

    if not email or " " in email:
        return False

    if email.count("@") != 1:
        return False

    name, domain = email.split("@")

    if not name or not domain:
        return False

    if "." not in domain:
        return False

    if domain.startswith(".") or domain.endswith("."):
        return False

    return True