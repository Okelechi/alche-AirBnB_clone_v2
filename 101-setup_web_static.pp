# Sets up a web server for the deployment of web_static
exec { 'apt-get-update':
  command => '/usr/bin/apt-get -y update',
}

package { 'nginx':
  ensure  => installed,
  require => Exec['apt-get-update'],
}

file { ['/data', '/data/web_static', '/data/web_static/releases',
        '/data/web_static/shared', '/data/web_static/releases/test']:
  ensure => directory,
}

file { '/data/web_static/releases/test/index.html':
  ensure  => file,
  content => "<html>\n  <head>\n  </head>\n  <body>\n    Holberton School\n  </body>\n</html>\n",
}

file { '/data/web_static/current':
  ensure => link,
  target => '/data/web_static/releases/test/',
  force  => true,
}

exec { 'chown-data':
  command  => 'chown -R ubuntu:ubuntu /data/',
  provider => shell,
  require  => File['/data/web_static/current', '/data/web_static/releases/test/index.html'],
}

exec { 'hbnb_static-location':
  command  => 'sed -i "s|listen 80 default_server;|listen 80 default_server;\n\tlocation /hbnb_static {\n\t\talias /data/web_static/current/;\n\t}|" /etc/nginx/sites-available/default',
  unless   => 'grep -q "location /hbnb_static" /etc/nginx/sites-available/default',
  provider => shell,
  require  => Package['nginx'],
  notify   => Service['nginx'],
}

service { 'nginx':
  ensure  => running,
  require => Package['nginx'],
}
