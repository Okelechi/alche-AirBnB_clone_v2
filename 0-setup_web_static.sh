#!/usr/bin/env bash
# Sets up a web server for the deployment of web_static
apt-get -y update
apt-get -y install nginx

mkdir -p /data/web_static/releases/test/
mkdir -p /data/web_static/shared/

echo "<html>
  <head>
  </head>
  <body>
    Holberton School
  </body>
</html>" > /data/web_static/releases/test/index.html

ln -sfn /data/web_static/releases/test/ /data/web_static/current

chown -R ubuntu:ubuntu /data/
chown -h ubuntu:ubuntu /data/web_static/current

if ! grep -q "location /hbnb_static" /etc/nginx/sites-available/default; then
    sed -i '/listen 80 default_server;/a \\n\tlocation /hbnb_static {\n\t\talias /data/web_static/current/;\n\t}' /etc/nginx/sites-available/default
fi

service nginx restart
exit 0
