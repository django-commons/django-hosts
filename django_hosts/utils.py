def normalize_scheme(scheme=None, default="//"):
    if scheme is None:
        scheme = default
    elif scheme.endswith(":"):
        scheme = "%s//" % scheme
    elif "//" not in scheme:
        scheme = "%s://" % scheme
    return scheme


def normalize_port(port=None):
    if port is None:
        return ""
    port = str(port).strip(":")
    return ":%s" % port if port else ""
