import os
'''
TEMPLATES[0]['DIRS'] = [os.path.join(BASE_DIR, 'templates')]

templates/base.html:
<!DOCTYPE html>
<html>
<head>
    <title>{% block title %}My Blog{% endblock %}</title>
</head>
<body>
    <header><h1>My Blog</h1></header>
    {% block content %}{% endblock %}
</body>
</html>
'''