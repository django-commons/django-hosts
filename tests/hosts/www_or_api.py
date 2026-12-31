from django_hosts import patterns, host

host_patterns = patterns(
    "",
    host(r"www|api", "tests.urls.simple", name="www_or_api"),
    host(r"other", "tests.urls.root", name="other"),
)
