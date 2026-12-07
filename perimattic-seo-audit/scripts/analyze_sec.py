from urllib.parse import urlparse
def section(u):
    path = urlparse(u).path
    parts = [x for x in path.split("/") if x]
    if not parts: return "home"
    if parts[0] == "products":
        return "products/" + parts[1] if len(parts) > 1 else "products(hub)"
    if parts[0] == "tools":
        return "tools"
    if parts[0] in ("what-we-do", "case-studies", "industries", "technologies", "white-papers"):
        return parts[0]
    if len(parts) == 1 and parts[0] in ("about", "contact", "partners", "privacy-policy", "terms-conditions", "blog"):
        return "core"
    return "blog-post"

