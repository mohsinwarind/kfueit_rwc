from . import data


def site(request):
    match = request.resolver_match
    return {
        "site": data.SITE,
        "nav": data.NAV,
        "writers": data.WRITERS,
        "current_page": match.view_name if match else "",
        "current_section": match.namespace if match else "",
    }
