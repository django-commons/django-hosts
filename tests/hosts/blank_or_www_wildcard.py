from django_hosts import patterns, host

host_patterns = patterns(
    "",
    host(r"|www", "tests.urls.root", name="blank_or_www"),
    host(r"(?P<subdomain>\w+)", "tests.urls.simple", name="wildcard"),
)
