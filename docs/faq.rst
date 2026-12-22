FAQ
===

Does django-hosts work with the Django Debug Toolbar?
-----------------------------------------------------

Yes, django-hosts works with `Django Debug toolbar`_ with the only
limitation that the toolbar's middleware has to be come *after*
django-hosts' ``HostsRequestMiddleware`` middleware, e.g.:

.. code-block:: python

    MIDDLEWARE = [
        "django_hosts.middleware.HostsRequestMiddleware",
        # your other middlewares..
        "debug_toolbar.middleware.DebugToolbarMiddleware",
        "django_hosts.middleware.HostsResponseMiddleware",
    ]

Also, you have to install `django-debug-toolbar 0.9.X`_ or higher.

.. _`Django Debug toolbar`: https://github.com/django-debug-toolbar/django-debug-toolbar/
.. _`django-debug-toolbar 0.9.X`: https://pypi.org/project/django-debug-toolbar/


My tests using client.post(...) are failing now, what should I do?
------------------------------------------------------------------

Yes, django-hosts might make your existing pytest tests fail if you are using
client.post(...). All you need to do is to set the correct SERVER_NAME on that call
depending on the host that should handle the call

.. code-block:: python

    client.post(..., SERVER_NAME="api-server.something")


How can I try two subdomains locally without editing my hosts file?
-------------------------------------------------------------------

With the ``api`` and ``beta`` host patterns from the overview, use the
following settings for local development:

.. code-block:: python

    PARENT_HOST = "example.test"
    ALLOWED_HOSTS = ["api.example.test", "beta.example.test"]

Start Django with ``python manage.py runserver 127.0.0.1:8000``. In a
second terminal, request the same path on each host:

.. code-block:: console

    $ curl --resolve api.example.test:8000:127.0.0.1 http://api.example.test:8000/
    $ curl --resolve beta.example.test:8000:127.0.0.1 http://beta.example.test:8000/

Each request connects to the same local server, but curl keeps the hostname
from the URL in the ``Host`` header. This lets django-hosts choose the
corresponding URLconf. Use a path served by both URLconfs if they don't
define a view at ``/``. The mapping applies only to that curl invocation.
